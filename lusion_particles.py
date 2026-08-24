import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Replace the particle setup and shader
old_particles = """        const fCount = 20000; // Massively denser
        const fPositions = new Float32Array(fCount * 3);
        const fSizes = new Float32Array(fCount);
        const fTypes = new Float32Array(fCount);

        for (let i = 0; i < fCount; i++) {
            fPositions[i * 3] = (Math.random() - 0.5) * 25; // wider
            // Distribution: cluster towards bottom but reach very high up
            // Using Math.pow to bias towards bottom but allow tall spikes
            let yDist = Math.pow(Math.random(), 1.5); 
            fPositions[i * 3 + 1] = (yDist * 16) - 8; // spread from -8 to +8 vertically
            fPositions[i * 3 + 2] = (Math.random() - 0.5) * 6; // deeper
            
            // Randomly make some particles huge (like the Lusion design)
            let isGiant = Math.random() > 0.98;
            fSizes[i] = isGiant ? Math.random() * 4.0 + 2.0 : Math.random() * 2.0 + 0.4;
            fTypes[i] = Math.floor(Math.random() * 4.0);
        }

        const fGeo = new THREE.BufferGeometry();
        fGeo.setAttribute('position', new THREE.BufferAttribute(fPositions, 3));
        fGeo.setAttribute('aSize', new THREE.BufferAttribute(fSizes, 1));
        fGeo.setAttribute('aType', new THREE.BufferAttribute(fTypes, 1));

        const fMat = new THREE.ShaderMaterial({
            uniforms: {
                uTime: { value: 0 },
                uMouse: { value: new THREE.Vector2(-999, -999) }
            },
            vertexShader: `
                uniform float uTime;
                uniform vec2 uMouse;
                attribute float aSize;
                attribute float aType;
                varying float vType;
                varying float vAlpha;

                void main() {
                    vType = aType;
                    vec3 pos = position;
                    pos.y += sin(pos.x * 0.8 + uTime * 0.8) * 0.6;
                    pos.y += cos(pos.z * 1.2 + uTime * 0.5) * 0.3;
                    pos.x += sin(pos.y * 0.5 + uTime * 0.3) * 0.2;

                    vec4 mvPos = modelViewMatrix * vec4(pos, 1.0);
                    vec2 mouseView = uMouse * 8.0;
                    float dist = distance(mvPos.xy, mouseView);
                    vAlpha = 1.0;
                    if (dist < 3.5) {
                        vec2 dir = normalize(mvPos.xy - mouseView);
                        float force = (3.5 - dist) / 3.5;
                        mvPos.xy += dir * force * 3.0;
                        vAlpha = 0.4 + dist / 3.5 * 0.6;
                    }
                    gl_PointSize = (aSize * 45.0) * (1.0 / -mvPos.z); // Much larger shapes
                    gl_Position = projectionMatrix * mvPos;
                }
            `,
            fragmentShader: `
                varying float vType;
                varying float vAlpha;
                void main() {
                    vec2 p = gl_PointCoord * 2.0 - 1.0;
                    float alpha = 0.0;
                    if (vType < 0.5) {
                        if (abs(p.x) < 0.7 && abs(p.y) < 0.7) alpha = 1.0;
                    } else if (vType < 1.5) {
                        if (length(p) < 0.7) alpha = 1.0;
                    } else if (vType < 2.5) {
                        float edge = step(p.y, 0.7 - abs(p.x) * 1.4);
                        float bot = step(-0.7, p.y);
                        alpha = edge * bot;
                    } else {
                        float h = step(abs(p.y), 0.25) * step(abs(p.x), 0.7);
                        float v = step(abs(p.x), 0.25) * step(abs(p.y), 0.7);
                        alpha = max(h, v);
                    }
                    if (alpha < 0.1) discard;
                    gl_FragColor = vec4(1.0, 1.0, 1.0, alpha * vAlpha);
                }
            `,"""

new_particles = """        const fCount = 45000; // Extremely dense like Lusion
        const fPositions = new Float32Array(fCount * 3);
        const fSizes = new Float32Array(fCount);
        const fTypes = new Float32Array(fCount);
        const fOffsets = new Float32Array(fCount); // random wave offset

        for (let i = 0; i < fCount; i++) {
            // Lusion's particles form a wave that is heavy on the left side and bottom.
            // X: bias towards left (-15 to +15), pow biases towards 0 (left)
            let xDist = Math.random();
            // 70% of particles on left half
            let xPos = xDist < 0.7 ? (Math.pow(xDist / 0.7, 1.5) * 15) - 15 : ((xDist - 0.7) / 0.3 * 15); 
            fPositions[i * 3] = xPos;
            
            // Y: bias heavily towards bottom (-10 to +10)
            let yDist = Math.pow(Math.random(), 2.5); // very heavily clustered at 0
            
            // If it's on the left, let it go higher
            let heightLimit = xPos < -5 ? 20 : (xPos < 0 ? 10 : 6);
            fPositions[i * 3 + 1] = (yDist * heightLimit) - 10; 
            
            fPositions[i * 3 + 2] = (Math.random() - 0.5) * 8; // deeper z-space
            
            // Much larger sizes, distinct shapes
            let size = Math.random() * 2.0 + 1.0; // base size
            if (Math.random() > 0.95) size *= 3.0; // 5% are giant shapes
            fSizes[i] = size;
            
            fTypes[i] = Math.floor(Math.random() * 4.0); // 0: square, 1: circle, 2: triangle, 3: cross
            fOffsets[i] = Math.random() * Math.PI * 2.0;
        }

        const fGeo = new THREE.BufferGeometry();
        fGeo.setAttribute('position', new THREE.BufferAttribute(fPositions, 3));
        fGeo.setAttribute('aSize', new THREE.BufferAttribute(fSizes, 1));
        fGeo.setAttribute('aType', new THREE.BufferAttribute(fTypes, 1));
        fGeo.setAttribute('aOffset', new THREE.BufferAttribute(fOffsets, 1));

        const fMat = new THREE.ShaderMaterial({
            uniforms: {
                uTime: { value: 0 },
                uMouse: { value: new THREE.Vector2(-999, -999) }
            },
            vertexShader: `
                uniform float uTime;
                uniform vec2 uMouse;
                attribute float aSize;
                attribute float aType;
                attribute float aOffset;
                varying float vType;
                varying float vAlpha;

                void main() {
                    vType = aType;
                    vec3 pos = position;
                    
                    // Fluid wave motion
                    pos.y += sin(pos.x * 0.4 + uTime * 1.5 + aOffset) * 0.8;
                    pos.x += cos(pos.y * 0.5 + uTime * 1.2 + aOffset) * 0.4;
                    pos.z += sin(pos.x * 0.6 + uTime * 0.8) * 0.5;

                    vec4 mvPos = modelViewMatrix * vec4(pos, 1.0);
                    
                    // Mouse Repulsion (violent like lusion)
                    vec2 mouseView = uMouse * 12.0; // mapping mouse to view space
                    float dist = distance(mvPos.xy, mouseView);
                    vAlpha = 1.0;
                    
                    if (dist < 5.0) {
                        vec2 dir = normalize(mvPos.xy - mouseView);
                        float force = (5.0 - dist) / 5.0;
                        // Push violently away
                        mvPos.xy += dir * force * 4.0;
                        mvPos.z += force * 2.0; // push into screen
                    }
                    
                    // INCREASED MULTIPLIER (250.0) so particles actually look large on high DPI
                    gl_PointSize = (aSize * 250.0) * (1.0 / -mvPos.z); 
                    gl_Position = projectionMatrix * mvPos;
                }
            `,
            fragmentShader: `
                varying float vType;
                varying float vAlpha;
                void main() {
                    // Crisp sharp edges for the shapes
                    vec2 p = gl_PointCoord * 2.0 - 1.0;
                    float alpha = 0.0;
                    
                    if (vType < 0.5) {
                        // Square
                        if (abs(p.x) < 0.75 && abs(p.y) < 0.75) alpha = 1.0;
                    } else if (vType < 1.5) {
                        // Circle
                        if (length(p) < 0.8) alpha = 1.0;
                    } else if (vType < 2.5) {
                        // Triangle
                        float edge = step(p.y, 0.7 - abs(p.x) * 1.5);
                        float bot = step(-0.7, p.y);
                        alpha = edge * bot;
                    } else {
                        // Cross (+)
                        float h = step(abs(p.y), 0.25) * step(abs(p.x), 0.8);
                        float v = step(abs(p.x), 0.25) * step(abs(p.y), 0.8);
                        alpha = max(h, v);
                    }
                    
                    if (alpha < 0.1) discard;
                    
                    // Solid white color
                    gl_FragColor = vec4(1.0, 1.0, 1.0, alpha * vAlpha);
                }
            `,"""

js = js.replace(old_particles, new_particles)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Particles rebuilt to match Lusion fluid density and massive scale!")
