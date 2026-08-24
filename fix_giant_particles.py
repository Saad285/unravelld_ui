import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Fix the giant particle bug
old_setup = """        const fCount = 45000; // Extremely dense like Lusion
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
        }"""

new_setup = """        const fCount = 30000; // Dense but balanced
        const fPositions = new Float32Array(fCount * 3);
        const fSizes = new Float32Array(fCount);
        const fTypes = new Float32Array(fCount);
        const fOffsets = new Float32Array(fCount);

        for (let i = 0; i < fCount; i++) {
            let xDist = Math.random();
            let xPos = xDist < 0.7 ? (Math.pow(xDist / 0.7, 1.5) * 15) - 15 : ((xDist - 0.7) / 0.3 * 15); 
            fPositions[i * 3] = xPos;
            
            let yDist = Math.pow(Math.random(), 2.5);
            let heightLimit = xPos < -5 ? 20 : (xPos < 0 ? 10 : 6);
            fPositions[i * 3 + 1] = (yDist * heightLimit) - 10; 
            
            fPositions[i * 3 + 2] = (Math.random() - 0.5) * 8;
            
            // Revert back to sane sizes
            let size = Math.random() * 0.5 + 0.1; // tiny dust base size
            if (Math.random() > 0.95) size *= 6.0; // 5% are larger distinct shapes
            fSizes[i] = size;
            
            fTypes[i] = Math.floor(Math.random() * 4.0);
            fOffsets[i] = Math.random() * Math.PI * 2.0;
        }"""

js = js.replace(old_setup, new_setup)

# Fix PointSize in vertexShader
old_point_size = "gl_PointSize = (aSize * 250.0) * (1.0 / -mvPos.z);"
new_point_size = "gl_PointSize = (aSize * 70.0) * (1.0 / -mvPos.z); // Fixed crazy scale"
js = js.replace(old_point_size, new_point_size)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Fixed giant particles bug.")
