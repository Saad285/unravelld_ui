function initWaterOverlay() {
    const canvas = document.createElement('canvas');
    canvas.id = 'water-ripple-overlay';
    Object.assign(canvas.style, {
        position: 'fixed',
        top: '0',
        left: '0',
        width: '100vw',
        height: '100vh',
        pointerEvents: 'none',
        zIndex: '9999'
    });
    document.body.appendChild(canvas);

    const gl = canvas.getContext('webgl', { alpha: true, premultipliedAlpha: false, depth: false, antialias: false });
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
        void main() { gl_Position = vec4(position, 0.0, 1.0); }
    `);

    const fs = compileShader(gl.FRAGMENT_SHADER, `
        precision highp float;
        uniform vec2 uResolution;
        uniform vec4 uRipples[32]; // x, y, age, intensity

        void main() {
            vec2 px = gl_FragCoord.xy;
            vec2 normal = vec2(0.0);
            
            for (int i = 0; i < 32; i++) {
                vec4 r = uRipples[i];
                if (r.z > 3.0 || r.w <= 0.0) continue; 
                
                vec2 diff = px - r.xy;
                float dist = length(diff);
                float radius = r.z * 400.0; // Speed of expanding ring
                
                float ringDist = abs(dist - radius);
                if (ringDist < 80.0 && dist > 0.0) { 
                    float phase = (dist - radius) * 0.12; // Frequency of ripples
                    float derivative = cos(phase);
                    
                    float decay = max(0.0, 1.0 - (r.z / 3.0)); // Fade out over 3s
                    decay *= smoothstep(80.0, 0.0, ringDist); // Soften edges
                    
                    vec2 dir = diff / dist;
                    normal += dir * derivative * decay * r.w;
                }
            }
            
            float alpha = length(normal) * 1.5;
            if (alpha < 0.01) discard;
            
            vec3 lightDir = normalize(vec3(-1.0, 1.0, 0.8));
            vec3 surfaceNormal = normalize(vec3(normal * -1.2, 1.0));
            
            float diffuse = dot(surfaceNormal, lightDir);
            float specular = pow(max(0.0, diffuse), 16.0);
            
            vec3 color = vec3(1.0);
            float opacity = 0.0;
            
            if (diffuse > 0.0) {
                opacity = specular * 0.8 + diffuse * 0.2; // Specular highlight
                color = vec3(1.0);
            } else {
                opacity = abs(diffuse) * 0.3; // Shadow refraction
                color = vec3(0.0);
            }
            
            opacity *= clamp(alpha, 0.0, 1.0);
            gl_FragColor = vec4(color, opacity);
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

    const ripples = new Float32Array(32 * 4); // 32 ripples, 4 floats each (x, y, age, intensity)
    let currentRippleIndex = 0;
    let lastSpawnTime = 0;

    function spawnRipple(x, y, intensity = 1.0) {
        const now = performance.now();
        if (now - lastSpawnTime < 30) return; // limit spawn rate
        lastSpawnTime = now;

        const idx = currentRippleIndex * 4;
        ripples[idx] = x;
        ripples[idx + 1] = canvas.height - y; // WebGL Y is inverted
        ripples[idx + 2] = 0.0; // age
        ripples[idx + 3] = intensity;

        currentRippleIndex = (currentRippleIndex + 1) % 32;
    }

    window.addEventListener('mousemove', (e) => spawnRipple(e.clientX, e.clientY, 0.8), { passive: true });
    window.addEventListener('touchmove', (e) => spawnRipple(e.touches[0].clientX, e.touches[0].clientY, 1.0), { passive: true });
    window.addEventListener('click', (e) => spawnRipple(e.clientX, e.clientY, 2.0));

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
        const dt = (now - lastTime) / 1000.0;
        lastTime = now;

        let active = false;
        for (let i = 0; i < 32; i++) {
            if (ripples[i * 4 + 2] < 3.0 && ripples[i * 4 + 3] > 0.0) {
                ripples[i * 4 + 2] += dt; // increase age
                active = true;
            }
        }

        if (active) {
            gl.clear(gl.COLOR_BUFFER_BIT);
            gl.uniform4fv(ripplesLoc, ripples);
            gl.drawArrays(gl.TRIANGLES, 0, 6);
        }
    }
    requestAnimationFrame(render);
}

// Add to the end of script.js
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initWaterOverlay);
} else {
    initWaterOverlay();
}
