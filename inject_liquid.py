import re

with open('d:\\unravelld designs\\unravelld-next\\src\\app\\globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

def inject_liquid(match):
    block = match.group(0)
    
    # We want to replace solid transparent backgrounds with the liquid gradient
    block = re.sub(r'background:\s*rgba\([0-9,\.\s]+\);', 'background: var(--glass-bg-light);', block)
    block = re.sub(r'background:\s*rgba\([0-9,\.\s]+\)\s*!important;', 'background: var(--glass-bg-light) !important;', block)
    
    # If not already injected, add the animation
    if 'animation: var(--liquid-anim)' not in block and 'animation: liquid-flow' not in block:
        if 'background:' in block or 'background-color:' in block:
            block = block.replace('}', ' background-size: 200% 200%; animation: var(--liquid-anim); }')
            
    return block

# Find css blocks that contain backdrop-filter
new_css = re.sub(r'\{[^{}]*backdrop-filter:[^{}]*\}', inject_liquid, css)

with open('d:\\unravelld designs\\unravelld-next\\src\\app\\globals.css', 'w', encoding='utf-8') as f:
    f.write(new_css)

print("Liquid glass gradients injected successfully!")
