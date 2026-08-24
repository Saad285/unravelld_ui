import re

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'r', encoding='utf-8') as f:
    page_content = f.read()

# Replace the tiny line SVG with the massive looping SVG
old_svg = """                    <!-- The Growing Line -->
                    <div class="stylescout-line-wrap">
                        <svg class="stylescout-svg-line" viewBox="0 0 2 100" preserveAspectRatio="none">
                            <line class="anim-line" x1="1" y1="0" x2="1" y2="100" />
                        </svg>
                    </div>"""

new_svg = """                    <!-- The Massive Looping Lusion Line -->
                    <div class="stylescout-line-wrap">
                        <svg class="stylescout-svg-line" viewBox="0 0 1000 1000" preserveAspectRatio="xMidYMid slice">
                            <path class="anim-line" d="M -200 800 C 200 900, 300 300, 500 300 C 700 300, 800 800, 1200 900" />
                        </svg>
                    </div>"""

page_content = page_content.replace(old_svg, new_svg)

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'w', encoding='utf-8') as f:
    f.write(page_content)

# Update CSS for stylescout-line-wrap
with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

old_css = """.stylescout-line-wrap {
    width: 100%;
    height: 12rem;
    display: flex;
    justify-content: center;
    margin-bottom: 6rem;
}

.stylescout-svg-line {
    width: 2px;
    height: 100%;
}

.stylescout-svg-line .anim-line {
    stroke: #111;
    stroke-width: 2px;
    /* We'll use stroke-dasharray and stroke-dashoffset via GSAP to draw */
}"""

new_css = """.stylescout-line-wrap {
    position: absolute;
    top: -20%;
    left: -10%;
    width: 120%;
    height: 140%;
    z-index: -1; /* Behind the glass cards */
    pointer-events: none;
}

.stylescout-svg-line {
    width: 100%;
    height: 100%;
    overflow: visible;
}

.stylescout-svg-line .anim-line {
    stroke: #4158D0; /* Beautiful deep blue like lusion */
    stroke-width: 80px; /* Massive thick stroke */
    stroke-linecap: round;
    fill: none;
    /* GSAP draws it */
}"""

css = css.replace(old_css, new_css)

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

# Update script.js trigger
with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

js = re.sub(r'scrollTrigger:\s*\{\s*trigger:\s*section,\s*start:\s*"top 70%",\s*end:\s*"top 20%",\s*scrub:\s*true\s*\}', 
           r'scrollTrigger: { trigger: section, start: "top 80%", end: "bottom 50%", scrub: 1 }', js)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Line effect injected.")
