import re

# 1. Read page.js
with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'r', encoding='utf-8') as f:
    html = f.read()

# 2. Find and remove the old Stage 3 (Brands) and Stage 4 (Blue Stage) and Stage 5 (Light Footer)
# We will just strip them out completely so only the new sections are visible.
start_marker = '                <!-- Stage 3: Brands We Track & Work With -->'
end_marker = '                <!-- End Lusion Track -->'

start_idx = html.find(start_marker)
end_idx = html.find(end_marker)

if start_idx != -1 and end_idx != -1:
    html = html[:start_idx] + "\n" + html[end_idx:]
    print("Old duplicate stages removed from page.js")
else:
    print("Could not find old stages to remove.")

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'w', encoding='utf-8') as f:
    f.write(html)

# 3. Read script.js
with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 4. Remove the masterTL animations for the deleted stages so GSAP doesn't error out
# We need to remove Sequence 3, Sequence 4, Sequence 5, and Sequence 6 from masterTL
seq3_start = '    // --- Sequence 3: Brands Grid Slide In, Stagger Reveal & Slide Out ---'
seq6_end = '    .to(".lusion-light-footer", { y: "-100%", duration: 1 }, 15);'

s3_idx = js.find(seq3_start)
s6_idx = js.find(seq6_end)

if s3_idx != -1 and s6_idx != -1:
    js = js[:s3_idx] + "\n" + js[s6_idx + len(seq6_end):]
    print("Old masterTL sequences removed from script.js")
else:
    print("Could not find old masterTL sequences.")

# Also the lusion-scroll-track height needs to be reduced since we removed 4 stages from the masterTL
# It was +=5000 or similar, but the CSS globals.css has lusion-scroll-track height: auto;
# GSAP script.js has end: "+=5000" in masterTL. Let's change it to "+=2000" since it's much shorter now.
js = js.replace('end: "+=5000",', 'end: "+=2000",')

# 5. The line animation in script.js (cardsLine) was added to masterTL, but lusion-blue-stage is gone!
# We need to move it back to a standalone ScrollTrigger tied to the NEW lusion-expertise-section.
old_line_anim = """    // Growing Irregular Line Behind Lusion Cards - added to masterTL
    const cardsLine = document.querySelector('.lusion-cards-anim-line');
    if (cardsLine) {
        const cardsLineLen = cardsLine.getTotalLength();
        gsap.set(cardsLine, { strokeDasharray: cardsLineLen, strokeDashoffset: cardsLineLen });
        masterTL.to(cardsLine, {
            strokeDashoffset: 0,
            ease: "power1.inOut",
            duration: 4
        }, 8.5); // starts when blue stage slides in, draws as cards fan out
    }"""

new_line_anim = """    // Growing Irregular Line Behind Lusion Cards (Standalone Trigger)
    const cardsLine = document.querySelector('.lusion-cards-anim-line');
    if (cardsLine) {
        const cardsLineLen = cardsLine.getTotalLength();
        gsap.set(cardsLine, { strokeDasharray: cardsLineLen, strokeDashoffset: cardsLineLen });
        gsap.to(cardsLine, {
            strokeDashoffset: 0,
            ease: "none",
            scrollTrigger: {
                trigger: ".lusion-expertise-section",
                start: "top 70%",
                end: "bottom 30%",
                scrub: 1
            }
        });
    }"""

js = js.replace(old_line_anim, new_line_anim)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Fixes applied successfully!")
