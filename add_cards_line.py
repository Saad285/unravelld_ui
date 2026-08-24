with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

new_css = """
/* ==========================================================================
   GROWING IRREGULAR LINE BEHIND LUSION CARDS
   ========================================================================== */
.lusion-cards-line-wrap {
    position: absolute;
    top: 0;
    left: -5%;
    width: 110%;
    height: 100%;
    z-index: 0;
    pointer-events: none;
    overflow: visible;
}
.lusion-cards-svg {
    width: 100%;
    height: 100%;
    overflow: visible;
}
.lusion-cards-anim-line {
    stroke: rgba(255, 255, 255, 0.35);
    stroke-width: 60px;
    stroke-linecap: round;
    stroke-linejoin: round;
    fill: none;
}
"""

css += new_css

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

# Add GSAP animation for this line in script.js
with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Add the line animation right after the expertise line animation
insert_after = """    // Expertise Moving Headline"""

new_gsap = """    // Growing Irregular Line Behind Lusion Cards
    const cardsLine = document.querySelector('.lusion-cards-anim-line');
    if (cardsLine) {
        const cardsLineLen = cardsLine.getTotalLength();
        gsap.set(cardsLine, { strokeDasharray: cardsLineLen, strokeDashoffset: cardsLineLen });
        gsap.to(cardsLine, {
            strokeDashoffset: 0,
            ease: "none",
            scrollTrigger: {
                trigger: ".lusion-blue-stage",
                start: "top 80%",
                end: "bottom 20%",
                scrub: 1
            }
        });
    }

    // Expertise Moving Headline"""

js = js.replace(insert_after, new_gsap)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Irregular line added!")
