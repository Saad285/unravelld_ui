import re

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Let's completely rewrite the text animation block to ensure it works reliably.
old_anim_func = """function initAdvancedTextAnimations() {"""

# We need to find the end of this function. Let's find "ScrollTrigger.refresh();\n    });\n}" or similar.
# Actually we can just find where it starts and then find the ending `}`.

old_part1 = """function initAdvancedTextAnimations() {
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
                    el.innerHTML += `<span class="word-wrap" style="display:inline-block; overflow:hidden;"><span class="char-inner" style="display:inline-block; transition: color 0.3s;">${char}</span></span>`;
                }
            });
        } else if (animType === 'blur-fade') {
            text.split(' ').forEach(word => {
                el.innerHTML += `<span class="word-wrap" style="display:inline-block; overflow:hidden;"><span class="word-inner" style="display:inline-block;">${word}</span></span>&nbsp;`;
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
                start: "top 85%", // Start animating when closer to center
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
            // skip if not visible
            if(rect.width === 0 && rect.height === 0) return;
            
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
                const rotate = (Math.random() - 0.5) * 45 * pushStrength;
                
                gsap.to(char, { x: pushX, y: pushY, rotation: rotate, color: "#4158D0", duration: 0.3, ease: "power2.out" });
            } else {
                gsap.to(char, { x: 0, y: 0, rotation: 0, color: "inherit", duration: 0.8, ease: "elastic.out(1, 0.3)" });
            }
        });
    };
    
    document.addEventListener('mousemove', (e) => handleRepel(e.clientX, e.clientY));
    document.addEventListener('touchmove', (e) => {
        if(e.touches.length > 0) handleRepel(e.touches[0].clientX, e.touches[0].clientY);
    });
}"""

# Actually, rather than guessing the exact string which might fail, let's use regex to replace the whole function.
# Function goes from `function initAdvancedTextAnimations() {` until the start of `// Initialize the Modular Text Animation System`

match = re.search(r'(function initAdvancedTextAnimations\(\) \{.*?\n\}\n)(?=\s*// Initialize the Modular)', js, re.DOTALL)
if match:
    new_func = """function initAdvancedTextAnimations() {
    const textElements = document.querySelectorAll('[data-text-anim]');
    const allChars = [];

    textElements.forEach(el => {
        const animType = el.getAttribute('data-text-anim');
        const text = el.innerText.trim();
        if (!text) return;
        
        // Only split if it hasn't been split yet
        if (!el.querySelector('.char-inner') && !el.querySelector('.word-inner')) {
            el.innerHTML = ''; // Clear original content
            
            // 1. Split Logic based on animation type
            if (animType === 'flip-3d' || animType === 'skew-slide') {
                text.split('').forEach(char => {
                    if (char === ' ') {
                        el.innerHTML += `<span class="char-mask" style="width: 0.3em; display: inline-block;">&nbsp;</span>`;
                    } else {
                        // The wrapper needs overflow: visible so the repel effect isn't clipped
                        el.innerHTML += `<span class="word-wrap" style="display:inline-block; overflow:visible;"><span class="char-inner" style="display:inline-block; transition: color 0.3s; pointer-events: none;">${char}</span></span>`;
                    }
                });
            } else if (animType === 'blur-fade') {
                text.split(' ').forEach(word => {
                    el.innerHTML += `<span class="word-wrap" style="display:inline-block; overflow:visible;"><span class="word-inner" style="display:inline-block;">${word}</span></span>&nbsp;`;
                });
            }
        }

        // 2. GSAP ScrollTrigger Animation Logic
        const targets = el.querySelectorAll('.char-inner, .word-inner');
        if (!targets.length) return;
        
        targets.forEach(t => {
            if (t.classList.contains('char-inner')) allChars.push(t);
        });

        // Set initial states explicitly again in case it stuck
        switch (animType) {
            case 'flip-3d':
                gsap.set(targets, { transformOrigin: "50% 100%", rotationX: -90, y: 40, opacity: 0 });
                break;
            case 'skew-slide':
                gsap.set(targets, { y: "120%", skewY: 10, opacity: 0 });
                break;
            case 'blur-fade':
                gsap.set(targets, { filter: "blur(10px)", opacity: 0, y: 20 });
                break;
        }

        // Check if this element is inside the pinned hero stage
        const isPinned = el.closest('#lusion-experience') !== null;
        
        let toVars = {
            duration: 1.2,
            stagger: 0.05,
            overwrite: "auto"
        };
        
        switch (animType) {
            case 'flip-3d':
                toVars.rotationX = 0; toVars.y = 0; toVars.opacity = 1; toVars.ease = "back.out(1.7)";
                break;
            case 'skew-slide':
                toVars.y = "0%"; toVars.skewY = 0; toVars.opacity = 1; toVars.ease = "power4.out";
                break;
            case 'blur-fade':
                toVars.filter = "blur(0px)"; toVars.opacity = 1; toVars.y = 0; toVars.ease = "power3.out";
                break;
        }

        // Always just play the animation after a small delay to ensure it renders correctly on load
        // because the hero section is visible immediately, and ScrollTrigger can bug out on pinned elements.
        setTimeout(() => {
            gsap.to(targets, toVars);
        }, 500);
    });

    // 3. Magnetic Repel Effect (Alive on Touch)
    const handleRepel = (clientX, clientY) => {
        allChars.forEach(char => {
            const rect = char.getBoundingClientRect();
            if(rect.width === 0 && rect.height === 0) return;
            
            const charX = rect.left + rect.width / 2;
            const charY = rect.top + rect.height / 2;
            const distX = clientX - charX;
            const distY = clientY - charY;
            const dist = Math.sqrt(distX * distX + distY * distY);
            
            const maxDist = 200; // Increased trigger distance so it feels more ALIVE
            
            if (dist < maxDist) {
                // Push away violently
                const pushStrength = (maxDist - dist) / maxDist;
                const pushX = -(distX / dist) * pushStrength * 80; // massive push
                const pushY = -(distY / dist) * pushStrength * 80;
                const rotate = (Math.random() - 0.5) * 90 * pushStrength;
                const scale = 1 + pushStrength * 0.5;
                
                gsap.to(char, { 
                    x: pushX, y: pushY, 
                    rotationZ: rotate, 
                    scale: scale,
                    color: "#4158D0", // Electric Blue
                    duration: 0.4, 
                    ease: "power2.out",
                    overwrite: "auto"
                });
            } else {
                // Snap back to place
                gsap.to(char, { 
                    x: 0, y: 0, 
                    rotationZ: 0, 
                    scale: 1,
                    color: "#ffffff", 
                    duration: 1.5, 
                    ease: "elastic.out(1, 0.3)",
                    overwrite: "auto"
                });
            }
        });
    };
    
    // Remove old listeners if any
    window.removeEventListener('mousemove', window._repelHandler);
    window.removeEventListener('touchmove', window._touchHandler);
    
    window._repelHandler = (e) => handleRepel(e.clientX, e.clientY);
    window._touchHandler = (e) => {
        if(e.touches.length > 0) handleRepel(e.touches[0].clientX, e.touches[0].clientY);
    };

    window.addEventListener('mousemove', window._repelHandler);
    window.addEventListener('touchmove', window._touchHandler, { passive: true });
}
"""
    js = js.replace(match.group(1), new_func)
    print("Fixed text animations and magnetic repel.")
else:
    print("Could not find initAdvancedTextAnimations block")

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)
