import re

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'r', encoding='utf-8') as f:
    html = f.read()

# Use regex to find and remove from "Stage 3" to "End Lusion Track"
pattern = r'(\s*<!-- Stage 3: Brands We Track & Work With -->.*?<!-- End Lusion Track -->)'
match = re.search(pattern, html, re.DOTALL)
if match:
    html = html.replace(match.group(1), '\n                <!-- End Lusion Track -->')
    print("Old duplicate stages removed from page.js")
else:
    print("Could not find old stages to remove using regex.")

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'w', encoding='utf-8') as f:
    f.write(html)

with open('d:/unravelld designs/unravelld-next/public/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

# Remove masterTL sequences 3, 4, 5
pattern_js = r'(\s*// --- Sequence 3: Brands Grid.*?\.to\("\.lusion-light-footer", { y: "-100%", duration: 1 }, 15\);)'
match_js = re.search(pattern_js, js, re.DOTALL)
if match_js:
    js = js.replace(match_js.group(1), '')
    print("Old masterTL sequences removed from script.js")
else:
    print("Could not find old masterTL sequences using regex.")

with open('d:/unravelld designs/unravelld-next/public/script.js', 'w', encoding='utf-8') as f:
    f.write(js)
