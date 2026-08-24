import re

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Fix the incorrect insertion at the top
css = re.sub(r'\.stylescout-card \{[\s\S]*?animation: var\(--liquid-anim\);\n\}\n', '', css, count=1)

# Now find the actual .stylescout-card block and replace it
new_block = """
.stylescout-card {
    background: var(--glass-bg-light);
    backdrop-filter: var(--ios-blur); -webkit-backdrop-filter: var(--ios-blur);
    border: 1px solid rgba(255,255,255,0.4);
    border-radius: 20px;
    padding: 2.5rem;
    box-shadow: 0 10px 30px rgba(0,0,0,0.08), inset 0 2px 3px rgba(255,255,255,0.6);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
    background-size: 200% 200%;
    animation: var(--liquid-anim);
}
"""

css = re.sub(r'\.stylescout-card \{[^}]+\}', new_block.strip(), css)

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Styles fixed.")
