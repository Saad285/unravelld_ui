import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

new_block = """    // Interactive Footer Particles (Gravity & Floor Bounce Physics)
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

        const fGeo = new THREE.BufferGeometry();
        const fCount = 15000; // Optimal count for physics and visibility
        const fPositions = new Float32Array(fCount * 3);
        const fVelocities = new Float32Array(fCount * 3);
        const fSizes = new Float32Array(fCount);

        for (let i = 0; i < fCount; i++) {
            // Spread them across the width
            let xPos = (Math.random() - 0.5) * 40; 
            // Start them falling from above
            let yPos = Math.random() * 20 - 5;
            // Random depth
            let zPos = (Math.random() - 0.5) * 5;
            
            fPositions[i * 3] = xPos;
            fPositions[i * 3 + 1] = yPos;
            fPositions[i * 3 + 2] = zPos;
            
            fVelocities[i*3] = (Math.random() - 0.5) * 0.1; 
            fVelocities[i*3+1] = 0; 
            fVelocities[i*3+2] = (Math.random() - 0.5) * 0.1;
            
            let size = Math.random() * 0.6 + 0.2;
            if (Math.random() > 0.95) size *= 4.0; // some large balls
            fSizes[i] = size;
        }

        fGeo.setAttribute('position', new THREE.BufferAttribute(fPositions, 3));
        fGeo.setAttribute('aSize', new THREE.BufferAttribute(fSizes, 1));

        const fMat = new THREE.ShaderMaterial({
            vertexShader: `
                attribute float aSize;
                void main() {
                    vec4 mvPos = modelViewMatrix * vec4(position, 1.0);
                    gl_PointSize = (aSize * 100.0) * (1.0 / -mvPos.z);
                    gl_Position = projectionMatrix * mvPos;
                }
            `,
            fragmentShader: `
                void main() {
                    vec2 center = gl_PointCoord - vec2(0.5);
                    float dist = length(center);
                    if (dist > 0.5) discard;
                    
                    // Anti-aliased circle
                    float alpha = smoothstep(0.5, 0.45, dist);
                    gl_FragColor = vec4(1.0, 1.0, 1.0, alpha);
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
        let pMouse = new THREE.Vector2(-999, -999);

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

        // Floor Y boundary
        const floorY = -12.0;

        function animFooter() {
            requestAnimationFrame(animFooter);
            if (fContainer && fContainer.getBoundingClientRect().top < window.innerHeight && fContainer.getBoundingClientRect().bottom > 0) {
                
                sMouse.lerp(fMouse, 0.15);
                
                // Physics constants
                let mwX = sMouse.x * 20.0;
                let mwY = sMouse.y * 12.0;
                let dxMouse = sMouse.x - pMouse.x;
                let dyMouse = sMouse.y - pMouse.y;
                let mouseSpeed = Math.sqrt(dxMouse*dxMouse + dyMouse*dyMouse) * 100.0;
                
                let posAttr = fGeo.attributes.position;
                let posArray = posAttr.array;
                
                for(let i=0; i<fCount; i++) {
                    let ix = i*3, iy = ix+1, iz = ix+2;
                    
                    let px = posArray[ix];
                    let py = posArray[iy];
                    let pz = posArray[iz];
                    
                    // Gravity
                    fVelocities[iy] -= 0.015; 
                    
                    // Mouse Interaction
                    let distToMouse = Math.sqrt((px-mwX)**2 + (py-mwY)**2);
                    if(distToMouse < 3.5 && sMouse.x > -990) {
                        let force = (3.5 - distToMouse) / 3.5;
                        
                        // Throw them upwards and outwards based on mouse movement
                        let punch = 0.1 + (mouseSpeed * 0.1);
                        fVelocities[ix] += (px - mwX) * force * punch;
                        fVelocities[iy] += Math.abs(py - mwY) * force * punch + 0.2; // always bounce up
                        fVelocities[iz] += (pz) * force * 0.1;
                    }
                    
                    // Floor Collision (Bounce)
                    if (py < floorY) {
                        py = floorY;
                        posArray[iy] = py;
                        fVelocities[iy] *= -0.5; // bounce energy loss
                        
                        // Friction on the floor
                        fVelocities[ix] *= 0.90;
                        fVelocities[iz] *= 0.90;
                    } else {
                        // Air friction
                        fVelocities[ix] *= 0.99;
                        fVelocities[iy] *= 0.99;
                        fVelocities[iz] *= 0.99;
                    }
                    
                    // Soft wall boundaries
                    if (px < -22) { px = -22; fVelocities[ix] *= -0.5; }
                    if (px > 22) { px = 22; fVelocities[ix] *= -0.5; }
                    
                    // Apply velocity
                    posArray[ix] += fVelocities[ix];
                    posArray[iy] += fVelocities[iy];
                    posArray[iz] += fVelocities[iz];
                }
                
                posAttr.needsUpdate = true;
                pMouse.copy(sMouse);
                
                fRenderer.render(fScene, fCamera);
            }
        }
        animFooter();
    }"""

# Use regex to replace the entire interactive footer particles block.
# We match from "// Interactive Footer Particles" down to "animFooter();" and the closing brace.
js = re.sub(r'    // Interactive Footer Particles.*?(?:fRenderLoop|animFooter)\(\);\s*\}', new_block, js, flags=re.DOTALL)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Applied Gravity + Floor Bounce physics to balls.")
