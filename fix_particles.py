import re

# Update script.js for denser, bigger, higher particles
with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Replace fCount and positions
old_particle_setup = """        const fCount = 5000;
        const fPositions = new Float32Array(fCount * 3);
        const fSizes = new Float32Array(fCount);
        const fTypes = new Float32Array(fCount);

        for (let i = 0; i < fCount; i++) {
            fPositions[i * 3] = (Math.random() - 0.5) * 20;
            fPositions[i * 3 + 1] = (Math.random() - 0.8) * 12;
            fPositions[i * 3 + 2] = (Math.random() - 0.5) * 4;
            fSizes[i] = Math.random() * 1.5 + 0.3;
            fTypes[i] = Math.floor(Math.random() * 4.0);
        }"""

new_particle_setup = """        const fCount = 20000; // Massively denser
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
        }"""

js = js.replace(old_particle_setup, new_particle_setup)

# Replace PointSize multiplier in vertexShader
old_point_size = "gl_PointSize = (aSize * 25.0) * (1.0 / -mvPos.z);"
new_point_size = "gl_PointSize = (aSize * 45.0) * (1.0 / -mvPos.z); // Much larger shapes"
js = js.replace(old_point_size, new_point_size)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Updated script.js particles")

# Update page.js for typography
with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'r', encoding='utf-8') as f:
    html = f.read()

old_heading = '<h2 class="cta-big-heading" style="font-size: 5rem; font-weight: 500; line-height: 1.1; color: #fff;">Let\'s work together!</h2>'
new_heading = '<h2 class="cta-big-heading" style="font-size: clamp(5rem, 12vw, 12rem); font-weight: 400; line-height: 1; letter-spacing: -0.02em; color: #fff;">Let\'s work together!</h2>'

html = html.replace(old_heading, new_heading)

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated page.js typography")
