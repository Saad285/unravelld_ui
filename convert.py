import re

def html_to_jsx(html):
    # Extract contents inside <body> </body>
    body_match = re.search(r'<body>(.*?)</body>', html, re.DOTALL)
    if not body_match:
        return html
    body_content = body_match.group(1)
    
    # Remove script tags from the body since we will move them to layout.js
    body_content = re.sub(r'<script.*?>.*?</script>', '', body_content, flags=re.DOTALL)
    
    # Replace class= with className=
    jsx = re.sub(r'\bclass=', 'className=', body_content)
    
    # Convert inline styles (heuristic approach for our specific styles)
    # We will just strip them or convert the specific ones we know.
    # We only have a few inline styles like style="background-image: url('...');" and style="pointer-events: none; opacity: 0; position: absolute;"
    jsx = re.sub(r'style="background-image: url\(\'(.*?)\'\);" *', r'style={{ backgroundImage: "url(\'\1\')" }}', jsx)
    jsx = re.sub(r'style="pointer-events: none; opacity: 0; position: absolute;"', r'style={{ pointerEvents: "none", opacity: 0, position: "absolute" }}', jsx)
    jsx = re.sub(r'style="background-image: url\(\'(.*?)\'\); display: none;"', r'style={{ backgroundImage: "url(\'\1\')", display: "none" }}', jsx)
    jsx = re.sub(r'style="width: 0.3em;"', r'style={{ width: "0.3em" }}', jsx)

    # Self closing tags
    jsx = re.sub(r'<img([^>]*?)(?<!/)>', r'<img\1 />', jsx)
    jsx = re.sub(r'<br([^>]*?)(?<!/)>', r'<br\1 />', jsx)
    jsx = re.sub(r'<input([^>]*?)(?<!/)>', r'<input\1 />', jsx)
    jsx = re.sub(r'<hr([^>]*?)(?<!/)>', r'<hr\1 />', jsx)
    jsx = re.sub(r'<source([^>]*?)(?<!/)>', r'<source\1 />', jsx)

    # Some comments might be weird but they are usually fine in JSX if they are outside tags.
    # Actually HTML comments <!-- --> inside JSX need to be {/* */}
    jsx = re.sub(r'<!--(.*?)-->', r'{/* \1 */}', jsx, flags=re.DOTALL)

    # Wrap in React component
    component = """
export default function Page() {
    return (
        <>
""" + jsx + """
        </>
    );
}
"""
    return component

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

jsx = html_to_jsx(html)

with open('unravelld-next/src/app/page.js', 'w', encoding='utf-8') as f:
    f.write(jsx)

print("Conversion complete!")
