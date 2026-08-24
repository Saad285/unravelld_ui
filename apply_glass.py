import re

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Add box-shadow: var(--glass-shadow-light); wherever background: var(--glass-bg-light); is used
# But avoid duplicating it if it's already there. We will replace:
# background: var(--glass-bg-light);
# with
# background: var(--glass-bg-light); box-shadow: var(--glass-shadow-light);

css = css.replace("background: var(--glass-bg-light);", "background: var(--glass-bg-light); box-shadow: var(--glass-shadow-light);")

# Also for the dark theme nav
old_dark_nav = 'body[data-theme="dark"] .nav { background: var(--glass-bg-dark); border-color: var(--glass-border-dark); box-shadow: 0 16px 40px rgba(0,0,0,0.5), inset 0 2px 3px rgba(255,255,255,0.1), inset 0 -2px 5px rgba(0,0,0,0.3); }'
new_dark_nav = 'body[data-theme="dark"] .nav { background: var(--glass-bg-dark); border-color: var(--glass-border-dark); box-shadow: var(--glass-shadow-dark); }'
css = css.replace(old_dark_nav, new_dark_nav)

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Applied iOS 26 glass shadows to all glass elements.")
