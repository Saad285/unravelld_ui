import re

with open('d:/unravelld designs/unravelld-next/src/app/page.js', 'r', encoding='utf-8') as f:
    content = f.read()

html = content[content.find('`'):content.rfind('`')]

p_tags = re.finditer(r'<p[^>]*>', html)
for p in p_tags:
    start = p.start()
    end_p = html.find('</p>', start)
    if end_p != -1:
        inner = html[start:end_p+4]
        if '<div' in inner:
            print("====================================")
            print(f"Found div inside p at index {start}")
            print(inner)
            print("====================================")
