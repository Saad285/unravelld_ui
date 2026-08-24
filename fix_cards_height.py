import re

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

# 1. Add min-height: 100vh to .lusion-blue-stage and remove overflow: hidden if it causes clipping
css = css.replace('.lusion-blue-stage {', '.lusion-blue-stage {\n    min-height: 100vh;')
# We can also safely remove overflow: hidden just in case, but min-height: 100vh should center it nicely.

# 2. Push the cards down more
css = css.replace('margin-top: 6rem;', 'margin-top: 12rem;')

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Pushed cards further down and gave the blue stage 100vh min-height to prevent clipping.")
