function initWaterOverlay() {
    const canvas = document.createElement('canvas');
    canvas.id = 'water-ripple-overlay';
    Object.assign(canvas.style, {
        position: 'absolute',
        top: '0',
        left: '0',
        width: '100%',
        height: '100%',
        pointerEvents: 'none',
        zIndex: '0' 
    });

    // Insert into video container behind the blur overlay
    const bgContainer = document.querySelector('.video-bg-container');
    if (bgContainer) {
        const overlay = bgContainer.querySelector('.video-bg-overlay');
        if (overlay) {
            bgContainer.insertBefore(canvas, overlay);
        } else {
            bgContainer.appendChild(canvas);
        }
        
        // Force hide the raw CSS videos so only WebGL shows, but keep container visible for the blur overlay
        const style = document.createElement('style');
        style.innerHTML = '.video-bg-container video { opacity: 0 !important; }';
        document.head.appendChild(style);
    } else {
        document.body.appendChild(canvas);
    }

    const gl = canvas.getContext('webgl', { alpha: false, antialias: false });
    if (!gl) return;

    function compileShader(type, source) {
        const s = gl.createShader(type);
        gl.shaderSource(s, source);
        gl.compileShader(s);
        if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) {
            console.error(gl.getShaderInfoLog(s));
            gl.deleteShader(s);
            return null;
        }
        return s;
    }

    const vs = compileShader(gl.VERTEX_SHADER, `
        attribute vec2 position;
        varying vec2 vUv;
        void main() { 
            // WebGL coordinates: -1 to 1. UV: 0 to 1
            vUv = position * 0.5 + 0.5;
            // Flip Y for texture mapping
            vUv.y = 1.0 - vUv.y;
            gl_Position = vec4(position, 0.0, 1.0); 
        }
    `);

    const fs = compileShader(gl.FRAGMENT_SHADER, `
        precision highp float;
        uniform vec2 uResolution;
        uniform sampler2D uTexture;
        uniform vec4 uRipples[32]; // x, y, age, intensity
        varying vec2 vUv;

        void main() {
            vec2 uv = vUv;
            vec2 px = gl_FragCoord.xy;
            vec2 offset = vec2(0.0);
            
            float aspect = uResolution.x / uResolution.y;

            for (int i = 0; i < 32; i++) {
                vec4 r = uRipples[i];
                float age = r.z;
                if (age <= 0.0 || age > 4.0 || r.w <= 0.0) continue; 
                
                vec2 ripUV = vec2(r.x / uResolution.x, r.y / uResolution.y);
                vec2 dir = uv - ripUV;
                dir.x *= aspect;
                
                float dist = length(dir);
                float radius = age * 0.15; // Expansion speed
                float diff = dist - radius;
                
                // Gaussian envelope for the ripple crest
                float envelope = exp(-diff * diff * 200.0);
                // Fade out over time
                float decay = max(0.0, 1.0 - age / 4.0);
                
                // Sine wave for the ripple shape
                float wave = sin(diff * 40.0 - age * 5.0);
                
                // Add the offset
                if (dist > 0.001) {
                    offset += (dir / dist) * wave * envelope * decay * 0.02 * r.w;
                }
            }
            
            vec2 finalUv = uv + offset;
            
            // Chromatic aberration based on displacement intensity
            float ca = length(offset) * 0.8;
            float red = texture2D(uTexture, finalUv + vec2(ca, 0.0)).r;
            float green = texture2D(uTexture, finalUv).g;
            float blue = texture2D(uTexture, finalUv - vec2(ca, 0.0)).b;
            
            gl_FragColor = vec4(red, green, blue, 1.0);
        }
    `);

    const program = gl.createProgram();
    gl.attachShader(program, vs);
    gl.attachShader(program, fs);
    gl.linkProgram(program);
    gl.useProgram(program);

    const posBuffer = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, posBuffer);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([
        -1, -1,  1, -1,  -1, 1,
        -1,  1,  1, -1,   1, 1
    ]), gl.STATIC_DRAW);

    const posLoc = gl.getAttribLocation(program, "position");
    gl.enableVertexAttribArray(posLoc);
    gl.vertexAttribPointer(posLoc, 2, gl.FLOAT, false, 0, 0);

    const resLoc = gl.getUniformLocation(program, "uResolution");
    const ripplesLoc = gl.getUniformLocation(program, "uRipples");
    const textureLoc = gl.getUniformLocation(program, "uTexture");

    // Texture Setup
    const texture = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, texture);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);

    const ripples = new Float32Array(32 * 4); // 32 ripples, 4 floats each
    let currentRippleIndex = 0;
    let lastSpawnTime = 0;

    // We track mouse position to spawn continuous smooth trail
    let mouseX = window.innerWidth / 2;
    let mouseY = window.innerHeight / 2;
    let isMoving = false;

    function spawnRipple(x, y, intensity = 1.0) {
        const now = performance.now();
        if (now - lastSpawnTime < 16) return; // limit spawn rate ~60fps
        lastSpawnTime = now;

        const idx = currentRippleIndex * 4;
        ripples[idx] = x;
        ripples[idx + 1] = canvas.height - y; // WebGL Y is inverted
        ripples[idx + 2] = 0.0; // age
        ripples[idx + 3] = intensity;

        currentRippleIndex = (currentRippleIndex + 1) % 32;
    }

    window.addEventListener('mousemove', (e) => {
        mouseX = e.clientX;
        mouseY = e.clientY;
        isMoving = true;
        spawnRipple(mouseX, mouseY, 1.5);
    });

    // Auto-spawn a gentle ripple in the center if idle to keep the video looking "alive"
    setInterval(() => {
        if (!isMoving) spawnRipple(window.innerWidth/2 + (Math.random()-0.5)*200, window.innerHeight/2 + (Math.random()-0.5)*200, 0.5);
        isMoving = false;
    }, 2000);

    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        gl.viewport(0, 0, canvas.width, canvas.height);
        gl.uniform2f(resLoc, canvas.width, canvas.height);
    }
    window.addEventListener('resize', resize);
    resize();

    let lastTime = performance.now();
    function render(now) {
        requestAnimationFrame(render);
        // Clamp dt so a backgrounded tab or a dropped frame doesn't make
        // ripple ages jump forward and look like a stutter/pop.
        const dt = Math.min((now - lastTime) / 1000.0, 1 / 30);
        lastTime = now;

        // Update ripple ages
        for (let i = 0; i < 32; i++) {
            if (ripples[i * 4 + 2] < 3.0 && ripples[i * 4 + 3] > 0.0) {
                ripples[i * 4 + 2] += dt; 
            }
        }

        // Get the active video to render
        let activeVideo = document.querySelector('.video-bg-container video.active');
        if (!activeVideo) activeVideo = document.querySelector('.video-bg-container video'); // fallback

        if (activeVideo && activeVideo.readyState >= 2) {
            gl.bindTexture(gl.TEXTURE_2D, texture);
            // Upload video frame to texture
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, activeVideo);
        }

        gl.clear(gl.COLOR_BUFFER_BIT);
        
        gl.activeTexture(gl.TEXTURE0);
        gl.bindTexture(gl.TEXTURE_2D, texture);
        gl.uniform1i(textureLoc, 0);

        gl.uniform4fv(ripplesLoc, ripples);
        gl.drawArrays(gl.TRIANGLES, 0, 6);
    }
    requestAnimationFrame(render);
}

// Add to the end of script
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initWaterOverlay);
} else {
    initWaterOverlay();
}
