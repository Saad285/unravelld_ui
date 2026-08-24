import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Replace the vertex shader logic
old_shader = """            void main() {
                vec3 pos = position;
                
                // Simplex / Curl Noise approximation for fluid swirl motion
                float time = uTime * 0.5;
                pos.x += sin(time + pos.y * 2.5) * 0.18;
                pos.y += cos(time + pos.z * 2.5) * 0.18;
                pos.z += sin(time + pos.x * 2.5) * 0.18;

                // Mouse Repulsion in 3D
                vec4 mvPos = modelViewMatrix * vec4(pos, 1.0);
                
                gl_PointSize = (18.0 * aScale) * (1.0 / -mvPos.z);
                gl_Position = projectionMatrix * mvPos;
                vDepth = -mvPos.z;
            }"""

new_shader = """            void main() {
                vec3 pos = position;
                
                // Simplex / Curl Noise approximation for fluid swirl motion
                float time = uTime * 0.5;
                pos.x += sin(time + pos.y * 2.5) * 0.18;
                pos.y += cos(time + pos.z * 2.5) * 0.18;
                pos.z += sin(time + pos.x * 2.5) * 0.18;

                vec4 mvPos = modelViewMatrix * vec4(pos, 1.0);
                
                // Mouse Repulsion in View Space
                // Map NDC (-1 to 1) to approximate View Space
                vec2 mouseView = uMouse * 4.5; 
                float dist = distance(mvPos.xy, mouseView);
                if (dist < 2.5) {
                    vec2 dir = normalize(mvPos.xy - mouseView);
                    float force = (2.5 - dist) / 2.5;
                    // Push outwards and slightly towards camera (z)
                    mvPos.xy += dir * force * 1.5;
                    mvPos.z += force * 1.0; 
                }
                
                gl_PointSize = (18.0 * aScale) * (1.0 / -mvPos.z);
                gl_Position = projectionMatrix * mvPos;
                vDepth = -mvPos.z;
            }"""

js = js.replace(old_shader, new_shader)

# Update the render loop to pass uMouse with lerp
old_render = """    function animateSwarm() {
        requestAnimationFrame(animateSwarm);
        const elapsedTime = clock.getElapsedTime();
        material.uniforms.uTime.value = elapsedTime;

        // Slow cinematic rotation of entire particle cloud
        particlesMesh.rotation.y = elapsedTime * 0.08;
        particlesMesh.rotation.x = Math.sin(elapsedTime * 0.05) * 0.1;

        renderer.render(scene, camera);
    }"""

new_render = """    // Smooth mouse lerping
    const smoothedMouse = new THREE.Vector2(-999, -999);
    
    function animateSwarm() {
        requestAnimationFrame(animateSwarm);
        const elapsedTime = clock.getElapsedTime();
        material.uniforms.uTime.value = elapsedTime;
        
        // Lerp mouse for smooth repulsion
        smoothedMouse.lerp(mouse, 0.08);
        material.uniforms.uMouse.value.copy(smoothedMouse);

        // Slow cinematic rotation of entire particle cloud
        particlesMesh.rotation.y = elapsedTime * 0.08;
        particlesMesh.rotation.x = Math.sin(elapsedTime * 0.05) * 0.1;

        renderer.render(scene, camera);
    }"""

js = js.replace(old_render, new_render)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Dust interaction injected.")
