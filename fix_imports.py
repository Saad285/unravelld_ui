import re

with open('d:\\unravelld designs\\unravelld-next\\public\\textShatter.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace naked three imports with CDN URLs
content = re.sub(r"from 'three'", "from 'https://unpkg.com/three@0.128.0/build/three.module.js'", content)
content = re.sub(r"from 'three/examples/jsm/(.*?)'", r"from 'https://unpkg.com/three@0.128.0/examples/jsm/\1'", content)

with open('d:\\unravelld designs\\unravelld-next\\public\\textShatter.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("textShatter.js imports fixed")
