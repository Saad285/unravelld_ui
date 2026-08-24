import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Find and replace the entire footer particle block
old_start = '    // Interactive Footer Particles\n    const footerCanvas'
old_start_r = '    // Interactive Footer Particles\r\n    const footerCanvas'

# Find the start index
idx = js.find(old_start)
if idx == -1:
    idx = js.find(old_start_r)
    
if idx == -1:
    print("ERROR: Could not find footer particle block start")
else:
    # Find the closing of this block: "animFooter();\n    }"
    end_marker = "animFooter();\n    }"
    end_marker_r = "animFooter();\r\n    }"
    
    end_idx = js.find(end_marker, idx)
    if end_idx == -1:
        end_idx = js.find(end_marker_r, idx)
    
    if end_idx == -1:
        print("ERROR: Could not find footer particle block end")
    else:
        end_idx += len(end_marker_r) if end_marker_r in js[end_idx:end_idx+30] else len(end_marker)
        
        new_footer = """    // Interactive Footer Particles (Points-based, proven approach)
    const footerCanvas = document.getElementById('footer-particle-canvas');
    if (footerCanvas && typeof THREE !== 'undefined') {
        const fContainer = footerCanvas.parentElement;
        let fW = fContainer.offsetWidth;
        let fH = fContainer.offsetHeight;

        const fScene = new THREE.Scene();
        const fCamera = new THREE.PerspectiveCamera(50, fW / fH, 0.1, 1000);
        fCamera.position.z = 8;

        const fRenderer = new THREE.WebGLRenderer({ canvas: footerCanvas, alpha: true, antialias: true });
        fRenderer.setSize(fW, fH);
        fRenderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

        const fCount = 5000;
        const fPositions = new Float32Array(fCount * 3);
        const fSizes = new Float32Array(fCount);
        const fTypes = new Float32Array(fCount);

        for (let i = 0; i < fCount; i++) {
            fPositions[i * 3] = (Math.random() - 0.5) * 20;
            fPositions[i * 3 + 1] = (Math.random() - 0.8) * 12;
            fPositions[i * 3 + 2] = (Math.random() - 0.5) * 4;
            fSizes[i] = Math.random() * 1.5 + 0.3;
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
                    gl_PointSize = (aSize * 25.0) * (1.0 / -mvPos.z);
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
            `,
            transparent: true,
            depthWrite: false
        });

        const fPoints = new THREE.Points(fGeo, fMat);
        fScene.add(fPoints);

        let fMouse = new THREE.Vector2(-999, -999);
        let sMouse = new THREE.Vector2(-999, -999);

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
        function animFooter() {
            requestAnimationFrame(animFooter);
            fMat.uniforms.uTime.value = fClock.getElapsedTime();
            sMouse.lerp(fMouse, 0.08);
            fMat.uniforms.uMouse.value.copy(sMouse);
            fRenderer.render(fScene, fCamera);
        }
        animFooter();
    }"""
        
        js = js[:idx] + new_footer + js[end_idx:]
        print("Footer particle block replaced successfully!")

# Also fix text animations - ensure they run after DOM is ready
# Remove double setTimeout wrapping if present
js = js.replace('setTimeout(() => setTimeout(() => initAdvancedTextAnimations(), 500);, 500);', 'setTimeout(() => { initAdvancedTextAnimations(); ScrollTrigger.refresh(); }, 800);')
js = js.replace('setTimeout(() => initAdvancedTextAnimations(), 500);', 'setTimeout(() => { initAdvancedTextAnimations(); ScrollTrigger.refresh(); }, 800);')

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("All fixes applied!")
