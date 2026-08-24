import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

new_block = """    // Interactive Footer Particles (CPU Physics Gravity + Sprites)
    const footerCanvas = document.getElementById('footer-particle-canvas');
    if (footerCanvas && typeof THREE !== 'undefined') {
        const fContainer = footerCanvas.parentElement;
        let fW = fContainer.offsetWidth;
        let fH = fContainer.offsetHeight;

        const fScene = new THREE.Scene();
        const fCamera = new THREE.PerspectiveCamera(60, fW / fH, 0.1, 100);
        fCamera.position.z = 25;

        const fRenderer = new THREE.WebGLRenderer({ canvas: footerCanvas, alpha: true, antialias: false });
        fRenderer.setSize(fW, fH);
        fRenderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
        
        // 1. GENERATE PERFECT ANTI-ALIASED TEXTURE (Circle, Square, Triangle, Cross)
        const generateSpriteTexture = () => {
            const canvas = document.createElement('canvas');
            canvas.width = 256; canvas.height = 256;
            const ctx = canvas.getContext('2d');
            ctx.fillStyle = '#ffffff';
            ctx.shadowColor = 'rgba(255, 255, 255, 0.5)';
            ctx.shadowBlur = 4;
            
            // 0: Circle (Top-Left)
            ctx.beginPath();
            ctx.arc(64, 64, 40, 0, Math.PI * 2);
            ctx.fill();
            
            // 1: Square (Top-Right)
            ctx.fillRect(128 + 24, 24, 80, 80);
            
            // 2: Triangle (Bottom-Left)
            ctx.beginPath();
            ctx.moveTo(64, 128 + 20);
            ctx.lineTo(64 + 46, 128 + 104);
            ctx.lineTo(64 - 46, 128 + 104);
            ctx.fill();
            
            // 3: Cross (Bottom-Right)
            ctx.fillRect(128 + 54, 128 + 24, 20, 80);
            ctx.fillRect(128 + 24, 128 + 54, 80, 20);
            
            const tex = new THREE.CanvasTexture(canvas);
            tex.minFilter = THREE.LinearFilter;
            return tex;
        };
        const spriteTex = generateSpriteTexture();

        // 2. PARTICLE SETUP WITH VELOCITIES
        const fGeo = new THREE.BufferGeometry();
        const fCount = 30000;
        const fPositions = new Float32Array(fCount * 3);
        const fBasePositions = new Float32Array(fCount * 3); // For spring physics
        const fVelocities = new Float32Array(fCount * 3);
        const fSizes = new Float32Array(fCount);
        const fTypes = new Float32Array(fCount);
        const fOffsets = new Float32Array(fCount);

        for (let i = 0; i < fCount; i++) {
            let xDist = Math.random();
            let xPos = xDist < 0.7 ? (Math.pow(xDist / 0.7, 1.5) * 15) - 15 : ((xDist - 0.7) / 0.3 * 15); 
            let yDist = Math.pow(Math.random(), 2.5);
            let heightLimit = xPos < -5 ? 20 : (xPos < 0 ? 10 : 6);
            let yPos = (yDist * heightLimit) - 10;
            let zPos = (Math.random() - 0.5) * 8;
            
            fPositions[i * 3] = xPos;
            fPositions[i * 3 + 1] = yPos;
            fPositions[i * 3 + 2] = zPos;
            
            fBasePositions[i * 3] = xPos;
            fBasePositions[i * 3 + 1] = yPos;
            fBasePositions[i * 3 + 2] = zPos;
            
            fVelocities[i*3] = 0; fVelocities[i*3+1] = 0; fVelocities[i*3+2] = 0;
            
            let size = Math.random() * 0.5 + 0.1;
            if (Math.random() > 0.95) size *= 6.0;
            fSizes[i] = size;
            fTypes[i] = Math.floor(Math.random() * 4.0);
            fOffsets[i] = Math.random() * Math.PI * 2.0;
        }

        fGeo.setAttribute('position', new THREE.BufferAttribute(fPositions, 3));
        fGeo.setAttribute('aSize', new THREE.BufferAttribute(fSizes, 1));
        fGeo.setAttribute('aType', new THREE.BufferAttribute(fTypes, 1));

        const fMat = new THREE.ShaderMaterial({
            uniforms: {
                map: { value: spriteTex }
            },
            vertexShader: `
                attribute float aSize;
                attribute float aType;
                varying vec2 vUvOffset;

                void main() {
                    vec4 mvPos = modelViewMatrix * vec4(position, 1.0);
                    
                    // Map type (0,1,2,3) to quadrants
                    float t = floor(aType + 0.5);
                    vec2 offset = vec2(0.0);
                    if (t == 1.0) offset = vec2(0.5, 0.0);
                    else if (t == 2.0) offset = vec2(0.0, 0.5);
                    else if (t == 3.0) offset = vec2(0.5, 0.5);
                    vUvOffset = offset;
                    
                    gl_PointSize = (aSize * 150.0) * (1.0 / -mvPos.z);
                    gl_Position = projectionMatrix * mvPos;
                }
            `,
            fragmentShader: `
                uniform sampler2D map;
                varying vec2 vUvOffset;
                void main() {
                    vec2 uv = (gl_PointCoord * 0.5) + vUvOffset;
                    vec4 texColor = texture2D(map, uv);
                    if (texColor.a < 0.1) discard;
                    gl_FragColor = texColor;
                }
            `,
            transparent: true,
            depthWrite: false,
            blending: THREE.AdditiveBlending
        });

        const fPoints = new THREE.Points(fGeo, fMat);
        fScene.add(fPoints);

        let fMouse = new THREE.Vector2(-999, -999);
        let sMouse = new THREE.Vector2(-999, -999);
        let pMouse = new THREE.Vector2(-999, -999); // prev mouse for velocity

        fContainer.addEventListener('mousemove', (e) => {
            const rect = fContainer.getBoundingClientRect();
            fMouse.x = ((e.clientX - rect.left) / fW) * 2 - 1;
            fMouse.y = -((e.clientY - rect.top) / fH) * 2 + 1;
        });
        fContainer.addEventListener('touchmove', (e) => {
            if (e.touches.length > 0) {
                const rect = fContainer.getBoundingClientRect();
                fMouse.x = ((e.touches[0].clientX - rect.left) / fW) * 2 - 1;
                fMouse.y = -((e.touches[0].clientY - rect.top) / fH) * 2 + 1;
            }
        }, { passive: true });
        fContainer.addEventListener('touchend', () => fMouse.set(-999, -999));
        fContainer.addEventListener('mouseleave', () => fMouse.set(-999, -999));

        window.addEventListener('resize', () => {
            if (!fContainer) return;
            fW = fContainer.offsetWidth;
            fH = fContainer.offsetHeight;
            fCamera.aspect = fW / fH;
            fCamera.updateProjectionMatrix();
            fRenderer.setSize(fW, fH);
        });

        const fClock = new THREE.Clock();

        function fRenderLoop() {
            if (fContainer && fContainer.getBoundingClientRect().top < window.innerHeight && fContainer.getBoundingClientRect().bottom > 0) {
                let time = fClock.getElapsedTime();
                sMouse.lerp(fMouse, 0.15);
                
                // Physics constants
                let mwX = sMouse.x * 20.0;
                let mwY = sMouse.y * 15.0;
                let dxMouse = sMouse.x - pMouse.x;
                let dyMouse = sMouse.y - pMouse.y;
                let mouseSpeed = Math.sqrt(dxMouse*dxMouse + dyMouse*dyMouse);
                
                let posAttr = fGeo.attributes.position;
                let posArray = posAttr.array;
                
                for(let i=0; i<fCount; i++) {
                    let ix = i*3, iy = ix+1, iz = ix+2;
                    let offset = fOffsets[i];
                    
                    // Wave target (base position + fluid undulation)
                    let bx = fBasePositions[ix];
                    let by = fBasePositions[iy];
                    let bz = fBasePositions[iz];
                    
                    let targetX = bx + Math.cos(by * 0.5 + time * 1.2 + offset) * 0.4;
                    let targetY = by + Math.sin(bx * 0.4 + time * 1.5 + offset) * 0.8;
                    let targetZ = bz + Math.sin(bx * 0.6 + time * 0.8) * 0.5;
                    
                    let px = posArray[ix];
                    let py = posArray[iy];
                    let pz = posArray[iz];
                    
                    // Mouse interaction
                    let distToMouse = Math.sqrt((px-mwX)**2 + (py-mwY)**2);
                    if(distToMouse < 4.0 && sMouse.x > -990) {
                        let force = (4.0 - distToMouse) / 4.0;
                        // Violent scatter
                        fVelocities[ix] += (px - mwX) / distToMouse * force * (0.2 + mouseSpeed * 3.0);
                        fVelocities[iy] += (py - mwY) / distToMouse * force * (0.2 + mouseSpeed * 3.0);
                        // Fly upwards (anti-gravity burst)
                        fVelocities[iy] += force * 0.3;
                        fVelocities[iz] += force * 0.4;
                    }
                    
                    // Gravity feel: constant slight downward pull
                    fVelocities[iy] -= 0.005;
                    
                    // Spring force pulling back to target (Elasticity)
                    fVelocities[ix] += (targetX - px) * 0.04;
                    fVelocities[iy] += (targetY - py) * 0.04;
                    fVelocities[iz] += (targetZ - pz) * 0.04;
                    
                    // Friction (slows them down)
                    fVelocities[ix] *= 0.86;
                    fVelocities[iy] *= 0.86;
                    fVelocities[iz] *= 0.86;
                    
                    // Apply velocity
                    posArray[ix] += fVelocities[ix];
                    posArray[iy] += fVelocities[iy];
                    posArray[iz] += fVelocities[iz];
                }
                
                posAttr.needsUpdate = true;
                pMouse.copy(sMouse);
                
                fRenderer.render(fScene, fCamera);
            }
            requestAnimationFrame(fRenderLoop);
        }
        fRenderLoop();
    }"""

# Use regex to find the entire block from "const footerCanvas" down to "fRenderLoop();" and the closing brace.
js = re.sub(r'    // Interactive Footer Particles.*?fRenderLoop\(\);\s*\}', new_block, js, flags=re.DOTALL)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Replaced particle code with Sprite physics code via regex.")
