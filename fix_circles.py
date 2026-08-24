import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Replace fragment shader and material settings
old_frag = """            fragmentShader: `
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
            `,
            transparent: true,
            depthWrite: false
        });"""

new_frag = """            fragmentShader: `
                varying float vAlpha;
                void main() {
                    vec2 center = gl_PointCoord - vec2(0.5);
                    float dist = length(center);
                    
                    if (dist > 0.5) {
                        discard;
                    }
                    
                    // Anti-aliasing / soft edge
                    float alpha = smoothstep(0.5, 0.45, dist);
                    
                    gl_FragColor = vec4(1.0, 1.0, 1.0, alpha * vAlpha);
                }
            `,
            transparent: true,
            depthWrite: false,
            blending: THREE.AdditiveBlending
        });"""

js = js.replace(old_frag, new_frag)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Fixed fragment shader to use smooth anti-aliased circles.")
