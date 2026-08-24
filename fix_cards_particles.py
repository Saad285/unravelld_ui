import re

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Fix cards too high up
css = css.replace('width: 100%; height: 440px; margin-bottom: 2rem;', 'width: 100%; height: 440px; margin-top: 6rem; margin-bottom: 2rem;')

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Update the sprite generator for ultra-high-res crispness
old_gen = """        // 1. GENERATE PERFECT ANTI-ALIASED TEXTURE (Circle, Square, Triangle, Cross)
        const generateSpriteTexture = () => {
            const canvas = document.createElement('canvas');
            canvas.width = 256; canvas.height = 256;
            const ctx = canvas.getContext('2d');
            ctx.fillStyle = '#ffffff';
            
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
        };"""

new_gen = """        // 1. GENERATE ULTRA-HIGH-RES TEXTURE (Circle, Square, Triangle, Cross)
        const generateSpriteTexture = () => {
            const canvas = document.createElement('canvas');
            canvas.width = 1024; canvas.height = 1024;
            const ctx = canvas.getContext('2d');
            ctx.fillStyle = '#ffffff';
            
            // 0: Circle (Top-Left 0,0 to 512,512)
            ctx.beginPath();
            ctx.arc(256, 256, 160, 0, Math.PI * 2);
            ctx.fill();
            
            // 1: Square (Top-Right 512,0 to 1024,512)
            ctx.fillRect(512 + 96, 96, 320, 320);
            
            // 2: Triangle (Bottom-Left 0,512 to 512,1024)
            ctx.beginPath();
            ctx.moveTo(256, 512 + 80);
            ctx.lineTo(256 + 185, 512 + 416);
            ctx.lineTo(256 - 185, 512 + 416);
            ctx.fill();
            
            // 3: Cross (Bottom-Right 512,512 to 1024,1024)
            ctx.fillRect(512 + 216, 512 + 96, 80, 320);
            ctx.fillRect(512 + 96, 512 + 216, 320, 80);
            
            const tex = new THREE.CanvasTexture(canvas);
            tex.minFilter = THREE.LinearMipMapLinearFilter;
            tex.magFilter = THREE.LinearFilter;
            tex.generateMipmaps = true;
            if (fRenderer.capabilities.getMaxAnisotropy) {
                tex.anisotropy = fRenderer.capabilities.getMaxAnisotropy();
            }
            return tex;
        };"""

js = js.replace(old_gen, new_gen)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("Applied fixes for cards position and crisp particles.")
