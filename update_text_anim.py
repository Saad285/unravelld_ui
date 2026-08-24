import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

new_func = """function initAdvancedTextAnimations() {
    const textElements = document.querySelectorAll('[data-text-anim]');
    const allChars = [];

    textElements.forEach(el => {
        const animType = el.getAttribute('data-text-anim');
        const text = el.innerText.trim();
        if (!text) return;
        el.innerHTML = ''; // Clear original content

        // 1. Split Logic based on animation type
        if (animType === 'flip-3d' || animType === 'skew-slide') {
            text.split('').forEach(char => {
                if (char === ' ') {
                    el.innerHTML += `<span class="char-mask" style="width: 0.3em; display: inline-block;">&nbsp;</span>`;
                } else {
                    el.innerHTML += `<span class="word-wrap"><span class="char-inner" style="display:inline-block; transition: color 0.3s;">${char}</span></span>`;
                }
            });
        } else if (animType === 'blur-fade') {
            text.split(' ').forEach(word => {
                el.innerHTML += `<span class="word-wrap"><span class="word-inner">${word}</span></span>&nbsp;`;
            });
        }

        // 2. GSAP ScrollTrigger Animation Logic
        const targets = el.querySelectorAll('.char-inner, .word-inner');
        if (!targets.length) return;
        
        targets.forEach(t => {
            if (t.classList.contains('char-inner')) allChars.push(t);
        });

        let toVars = {
            duration: 1.2,
            stagger: 0.05,
            scrollTrigger: {
                trigger: el,
                start: "top 60%", // Start animating when closer to center
                toggleActions: "play none none none"
            }
        };

        switch (animType) {
            case 'flip-3d':
                gsap.set(targets, { transformOrigin: "50% 100%", rotationX: -90, y: 40, opacity: 0 });
                toVars.rotationX = 0;
                toVars.y = 0;
                toVars.opacity = 1;
                toVars.ease = "back.out(1.7)";
                break;
            case 'skew-slide':
                gsap.set(targets, { y: "120%", skewY: 10, opacity: 0 });
                toVars.y = "0%";
                toVars.skewY = 0;
                toVars.opacity = 1;
                toVars.ease = "power4.out";
                break;
            case 'blur-fade':
                gsap.set(targets, { filter: "blur(10px)", opacity: 0, y: 20 });
                toVars.filter = "blur(0px)";
                toVars.opacity = 1;
                toVars.y = 0;
                toVars.ease = "power3.out";
                break;
        }

        gsap.to(targets, toVars);
    });

    // 3. Magnetic Repel Effect (Alive on Touch)
    const handleRepel = (clientX, clientY) => {
        allChars.forEach(char => {
            const rect = char.getBoundingClientRect();
            const charX = rect.left + rect.width / 2;
            const charY = rect.top + rect.height / 2;
            const distX = clientX - charX;
            const distY = clientY - charY;
            const dist = Math.sqrt(distX * distX + distY * distY);
            
            const maxDist = 120; // Trigger distance
            
            if (dist < maxDist) {
                // Push away
                const pushStrength = (maxDist - dist) / maxDist;
                const pushX = -(distX / dist) * pushStrength * 40;
                const pushY = -(distY / dist) * pushStrength * 40;
                
                gsap.to(char, {
                    x: pushX,
                    y: pushY,
                    scale: 1.1 + (pushStrength * 0.2),
                    color: '#fff',
                    duration: 0.2,
                    ease: "power2.out",
                    overwrite: "auto"
                });
            } else {
                // Spring back
                gsap.to(char, {
                    x: 0,
                    y: 0,
                    scale: 1,
                    color: '', // Revert to original
                    duration: 0.8,
                    ease: "elastic.out(1, 0.3)",
                    overwrite: "auto"
                });
            }
        });
    };

    window.addEventListener('mousemove', (e) => handleRepel(e.clientX, e.clientY));
    window.addEventListener('touchmove', (e) => {
        if (e.touches.length > 0) {
            handleRepel(e.touches[0].clientX, e.touches[0].clientY);
        }
    }, { passive: true });
}"""

# Replace the old function block
js = re.sub(r'function initAdvancedTextAnimations\(\) \{[\s\S]*?\}\s*// Initialize the Modular Text Animation System', new_func + '\n\n// Initialize the Modular Text Animation System', js)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Text animation updated!")
