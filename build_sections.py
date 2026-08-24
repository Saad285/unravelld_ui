import re

# 1. Update page.js
with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'r', encoding='utf-8') as f:
    page_content = f.read()

# Fix SVG viewBox and container
old_svg_section = """                    <!-- The Massive Looping Lusion Line -->
                    <div class="stylescout-line-wrap">
                        <svg class="stylescout-svg-line" viewBox="0 0 1000 1000" preserveAspectRatio="xMidYMid slice">
                            <path class="anim-line" d="M -200 800 C 200 900, 300 300, 500 300 C 700 300, 800 800, 1200 900" />
                        </svg>
                    </div>"""

new_svg_section = """                    <!-- The Massive Looping Lusion Line -->
                    <div class="stylescout-line-wrap">
                        <svg class="stylescout-svg-line" viewBox="0 0 1000 500" preserveAspectRatio="xMidYMid meet">
                            <path class="anim-line" d="M -100 400 C 200 450, 250 50, 500 50 C 750 50, 800 450, 1100 400" />
                        </svg>
                    </div>"""

page_content = page_content.replace(old_svg_section, new_svg_section)

# Append new sections after Lusion Experience
new_sections = """
            <!-- BRANDS WE WORK WITH (Black Screen Marquee) -->
            <section class="lusion-brands-section" id="lusion-brands">
                <div class="brands-header">
                    <span class="lusion-tag">LUSION</span>
                    <h2 class="brands-title">BRANDS WE WORK WITH</h2>
                    <p class="brands-subtitle">TRUSTED BY GLOBAL BRANDS,<br>CULTURAL INSTITUTIONS, AND<br>FORWARD THINKING TEAMS.</p>
                </div>
                <div class="brands-marquee-wrap">
                    <div class="brands-marquee">
                        <div class="brand-logo">Google</div>
                        <div class="brand-logo">Apple</div>
                        <div class="brand-logo">Sony</div>
                        <div class="brand-logo">Porsche</div>
                        <div class="brand-logo">Calvin Klein</div>
                        <div class="brand-logo">NVIDIA</div>
                        <!-- Duplicate for infinite loop -->
                        <div class="brand-logo">Google</div>
                        <div class="brand-logo">Apple</div>
                        <div class="brand-logo">Sony</div>
                        <div class="brand-logo">Porsche</div>
                        <div class="brand-logo">Calvin Klein</div>
                        <div class="brand-logo">NVIDIA</div>
                    </div>
                </div>
            </section>

            <!-- AREA OF EXPERTISE (Blue Screen) -->
            <section class="lusion-expertise-section" id="lusion-expertise">
                <div class="expertise-header">
                    <span class="lusion-tag">LUSION</span>
                    <p class="expertise-desc">MULTIDISCIPLINARY EXPERTISE ACROSS<br>STRATEGY, CREATIVE, TECHNOLOGY, AND<br>PRODUCTION.</p>
                </div>
                
                <!-- Moving Headline -->
                <div class="expertise-title-wrap">
                    <h2 class="expertise-title-moving">AREA OF EXPERTISE</h2>
                </div>

                <!-- Cards with Growing Line behind them -->
                <div class="expertise-content-wrap">
                    <div class="expertise-line-wrap">
                        <svg class="expertise-svg-line" viewBox="0 0 1000 300" preserveAspectRatio="none">
                            <path class="expertise-anim-line" d="M -100 150 Q 250 -50, 500 150 T 1100 150" />
                        </svg>
                    </div>
                    
                    <div class="expertise-cards-grid">
                        <div class="exp-card">
                            <h3 class="exp-title">STRATEGY</h3>
                            <ul class="exp-list">
                                <li>Digital Experience Strategy</li>
                                <li>Technology Strategy</li>
                                <li>Creative Direction</li>
                            </ul>
                            <h3 class="exp-title-inverted">STRATEGY</h3>
                        </div>
                        <div class="exp-card">
                            <h3 class="exp-title">CREATIVE</h3>
                            <ul class="exp-list">
                                <li>Art Direction</li>
                                <li>UX/UI Design</li>
                                <li>Motion Design</li>
                            </ul>
                            <h3 class="exp-title-inverted">CREATIVE</h3>
                        </div>
                        <div class="exp-card">
                            <h3 class="exp-title">TECH</h3>
                            <ul class="exp-list">
                                <li>WebGL Development</li>
                                <li>Front End Development</li>
                                <li>Unity/Unreal</li>
                            </ul>
                            <h3 class="exp-title-inverted">TECH</h3>
                        </div>
                        <div class="exp-card">
                            <h3 class="exp-title">PRODUCTION</h3>
                            <ul class="exp-list">
                                <li>Procedural Modeling</li>
                                <li>3D Asset Creation</li>
                                <li>Animation</li>
                            </ul>
                            <h3 class="exp-title-inverted">PRODUCTION</h3>
                        </div>
                    </div>
                </div>
            </section>
            
            <!-- LETS WORK TOGETHER (Interactive Footer) -->
            <section class="lusion-footer-section" id="lusion-footer">
                <canvas id="footer-particle-canvas"></canvas>
                <div class="footer-content">
                    <span class="footer-tag">IS YOUR BIG IDEA READY TO GO WILD?</span>
                    <h1 class="footer-title">Let's work<br>together!</h1>
                </div>
            </section>
"""

# Inject after lusion-experience
page_content = page_content.replace('                </section>\n            </div>', '                </section>\n            </div>' + new_sections)

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'w', encoding='utf-8') as f:
    f.write(page_content)


# 2. Update globals.css
with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

old_css_line = """.stylescout-line-wrap {
    position: absolute;
    top: -20%;
    left: -10%;
    width: 120%;
    height: 140%;
    z-index: -1; /* Behind the glass cards */
    pointer-events: none;
}"""

new_css_line = """.stylescout-line-wrap {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: -1; 
    pointer-events: none;
    overflow: hidden;
}"""

css = css.replace(old_css_line, new_css_line)

new_styles = """
/* ==========================================================================
   BRANDS SECTION
   ========================================================================== */
.lusion-brands-section {
    position: relative;
    width: 100%;
    background: #000;
    color: #fff;
    padding: 8rem 2rem;
    overflow: hidden;
    z-index: 20;
}
.brands-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    max-width: 1400px;
    margin: 0 auto 6rem auto;
}
.brands-title {
    font-size: 4rem;
    font-weight: 500;
    letter-spacing: -0.02em;
}
.brands-subtitle {
    font-size: 0.85rem;
    text-align: right;
    opacity: 0.7;
    line-height: 1.4;
}

.brands-marquee-wrap {
    width: 100%;
    overflow: hidden;
    white-space: nowrap;
    display: flex;
}
.brands-marquee {
    display: inline-flex;
    align-items: center;
    gap: 6rem;
    animation: scroll-marquee 20s linear infinite;
    padding-right: 6rem;
}
.brand-logo {
    font-size: 2.5rem;
    font-weight: bold;
    opacity: 0.8;
}

@keyframes scroll-marquee {
    0% { transform: translateX(0); }
    100% { transform: translateX(-50%); }
}

/* ==========================================================================
   EXPERTISE SECTION
   ========================================================================== */
.lusion-expertise-section {
    position: relative;
    width: 100%;
    background: #1b36ff;
    color: #fff;
    padding: 6rem 0;
    overflow: hidden;
    z-index: 20;
}
.expertise-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    padding: 0 4rem;
    margin-bottom: 2rem;
}
.expertise-desc {
    font-size: 0.85rem;
    text-align: right;
    line-height: 1.4;
    font-weight: 500;
}

.expertise-title-wrap {
    width: 100%;
    overflow: hidden;
    margin-bottom: 4rem;
}
.expertise-title-moving {
    font-size: 15vw;
    font-weight: 500;
    white-space: nowrap;
    line-height: 1;
    /* GSAP will translate this */
}

.expertise-content-wrap {
    position: relative;
    padding: 4rem;
}
.expertise-cards-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 2rem;
    position: relative;
    z-index: 2;
}
.exp-card {
    background: #fff;
    color: #000;
    border-radius: 20px;
    padding: 3rem 2rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 450px;
}
.exp-title {
    font-size: 1.5rem;
    font-weight: 500;
    margin-bottom: 2rem;
}
.exp-list {
    list-style: none;
    padding: 0;
    margin: 0;
    flex-grow: 1;
}
.exp-list li {
    padding: 1rem 0;
    border-bottom: 1px dotted rgba(0,0,0,0.2);
    font-size: 0.95rem;
}
.exp-title-inverted {
    font-size: 2rem;
    font-weight: 500;
    transform: rotate(180deg);
    text-align: left;
    margin-top: 2rem;
}

.expertise-line-wrap {
    position: absolute;
    top: 20%;
    left: 0;
    width: 100%;
    height: 60%;
    z-index: 1;
    pointer-events: none;
}
.expertise-svg-line {
    width: 100%;
    height: 100%;
    overflow: visible;
}
.expertise-anim-line {
    stroke: #fff;
    stroke-width: 40px;
    stroke-linecap: round;
    fill: none;
}

/* ==========================================================================
   FOOTER SECTION
   ========================================================================== */
.lusion-footer-section {
    position: relative;
    width: 100%;
    height: 100vh;
    background: #1b36ff;
    color: #fff;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    z-index: 20;
}
#footer-particle-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    z-index: 1;
}
.footer-content {
    position: relative;
    z-index: 10;
    text-align: center;
    pointer-events: none;
}
.footer-tag {
    font-size: 0.85rem;
    letter-spacing: 0.05em;
    margin-bottom: 2rem;
    display: block;
}
.footer-title {
    font-size: 8rem;
    font-weight: 500;
    line-height: 1.1;
    letter-spacing: -0.03em;
}
"""

css += new_styles
with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)


# 3. Update script.js (Fix Text + GSAP + Footer Particles)
with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Fix masterTL to not fade out hero content opacity so it doesn't fight
js = js.replace('scale: 0.75, opacity: 0, y: -80, duration: 1', 'scale: 0.75, y: -80, duration: 1')

# Add Expertise GSAP and Footer logic
new_js_logic = """
    // Expertise Moving Headline
    const expTitle = document.querySelector('.expertise-title-moving');
    if (expTitle) {
        gsap.to(expTitle, {
            xPercent: -50,
            ease: "none",
            scrollTrigger: {
                trigger: ".lusion-expertise-section",
                start: "top bottom",
                end: "bottom top",
                scrub: true
            }
        });
    }

    // Expertise SVG Line
    const expLine = document.querySelector('.expertise-anim-line');
    if (expLine) {
        const expLength = expLine.getTotalLength();
        gsap.set(expLine, { strokeDasharray: expLength, strokeDashoffset: expLength });
        gsap.to(expLine, {
            strokeDashoffset: 0,
            ease: "none",
            scrollTrigger: {
                trigger: ".expertise-content-wrap",
                start: "top 80%",
                end: "bottom 50%",
                scrub: 1
            }
        });
    }

    // Interactive Footer Particles
    const footerCanvas = document.getElementById('footer-particle-canvas');
    if (footerCanvas && typeof THREE !== 'undefined') {
        const fContainer = footerCanvas.parentElement;
        const fScene = new THREE.Scene();
        const fCamera = new THREE.PerspectiveCamera(50, fContainer.offsetWidth / fContainer.offsetHeight, 0.1, 1000);
        fCamera.position.z = 10;

        const fRenderer = new THREE.WebGLRenderer({ canvas: footerCanvas, alpha: true, antialias: true });
        fRenderer.setSize(fContainer.offsetWidth, fContainer.offsetHeight);
        fRenderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

        // Create instanced geometries for triangles, squares, crosses
        const fCount = 4000;
        const fGeo = new THREE.InstancedBufferGeometry();
        
        // Base shape: simple quad
        const baseGeo = new THREE.PlaneGeometry(0.15, 0.15);
        fGeo.index = baseGeo.index;
        fGeo.attributes.position = baseGeo.attributes.position;
        fGeo.attributes.uv = baseGeo.attributes.uv;

        const iPos = new Float32Array(fCount * 3);
        const iType = new Float32Array(fCount); // 0=square, 1=circle, 2=triangle, 3=cross

        for(let i=0; i<fCount; i++) {
            iPos[i*3] = (Math.random() - 0.5) * 30;
            iPos[i*3+1] = (Math.random() - 0.5) * 15 - 5; // concentrated at bottom
            iPos[i*3+2] = (Math.random() - 0.5) * 5;
            iType[i] = Math.floor(Math.random() * 4);
        }

        fGeo.setAttribute('iPos', new THREE.InstancedBufferAttribute(iPos, 3));
        fGeo.setAttribute('iType', new THREE.InstancedBufferAttribute(iType, 1));

        const fMat = new THREE.ShaderMaterial({
            uniforms: {
                uTime: { value: 0 },
                uMouse: { value: new THREE.Vector2(-999, -999) }
            },
            vertexShader: `
                uniform float uTime;
                uniform vec2 uMouse;
                attribute vec3 iPos;
                attribute float iType;
                varying float vType;
                varying vec2 vUv;
                
                void main() {
                    vType = iType;
                    vUv = uv;
                    
                    vec3 pos = iPos;
                    // Wave motion
                    pos.y += sin(pos.x * 0.5 + uTime) * 1.5;
                    
                    // Mouse Repel
                    vec2 mouseWorld = uMouse * 15.0;
                    float dist = distance(pos.xy, mouseWorld);
                    if(dist < 4.0) {
                        vec2 dir = normalize(pos.xy - mouseWorld);
                        float force = (4.0 - dist) / 4.0;
                        pos.xy += dir * force * 3.0;
                    }
                    
                    // Combine instance position with base geometry
                    vec4 mvPos = modelViewMatrix * vec4(pos, 1.0);
                    // Add vertex position
                    mvPos.xyz += position * 1.5;
                    
                    gl_Position = projectionMatrix * mvPos;
                }
            `,
            fragmentShader: `
                varying float vType;
                varying vec2 vUv;
                
                void main() {
                    vec2 p = vUv * 2.0 - 1.0;
                    float alpha = 1.0;
                    
                    if (vType < 0.5) {
                        // Square
                        if (abs(p.x) > 0.8 || abs(p.y) > 0.8) alpha = 0.0;
                    } else if (vType < 1.5) {
                        // Circle
                        if (length(p) > 0.8) alpha = 0.0;
                    } else if (vType < 2.5) {
                        // Triangle
                        if (p.y > 0.8 || p.y < (abs(p.x)*2.0 - 0.8)) alpha = 0.0;
                    } else {
                        // Cross
                        if (abs(p.x) > 0.3 && abs(p.y) > 0.3) alpha = 0.0;
                    }
                    
                    if (alpha < 0.5) discard;
                    gl_FragColor = vec4(1.0, 1.0, 1.0, 1.0);
                }
            `,
            transparent: true,
            side: THREE.DoubleSide
        });

        const fMesh = new THREE.Mesh(fGeo, fMat);
        fScene.add(fMesh);

        let fMouse = new THREE.Vector2(-999, -999);
        let sMouse = new THREE.Vector2(-999, -999);
        fContainer.addEventListener('mousemove', (e) => {
            const rect = fContainer.getBoundingClientRect();
            fMouse.x = ((e.clientX - rect.left) / fContainer.offsetWidth) * 2 - 1;
            fMouse.y = -((e.clientY - rect.top) / fContainer.offsetHeight) * 2 + 1;
        });

        const fClock = new THREE.Clock();
        function animFooter() {
            requestAnimationFrame(animFooter);
            fMat.uniforms.uTime.value = fClock.getElapsedTime();
            sMouse.lerp(fMouse, 0.1);
            fMat.uniforms.uMouse.value.copy(sMouse);
            fRenderer.render(fScene, fCamera);
        }
        animFooter();
    }
"""

js = js.replace('// Initialize the Modular Text Animation System', new_js_logic + '\n\n// Initialize the Modular Text Animation System')

# Add setTimeout to initAdvancedTextAnimations to avoid hydration wipe
js = js.replace('initAdvancedTextAnimations();', 'setTimeout(() => initAdvancedTextAnimations(), 500);')

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Build script complete.")
