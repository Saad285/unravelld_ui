import re

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Replace ios-blur definition
css = re.sub(r'--ios-blur:.*?;', '--ios-blur: blur(40px) saturate(200%) contrast(110%);', css)

# Replace the stylescout-card CSS
card_css = """
.stylescout-card {
    background: linear-gradient(135deg, rgba(255,255,255,0.6) 0%, rgba(255,255,255,0.2) 100%);
    backdrop-filter: var(--ios-blur); -webkit-backdrop-filter: var(--ios-blur);
    border: 1px solid rgba(255,255,255,0.6);
    border-bottom-color: rgba(255,255,255,0.3);
    border-right-color: rgba(255,255,255,0.3);
    border-radius: 32px; /* Apple signature super-ellipse */
    padding: 3rem;
    box-shadow: 0 20px 50px rgba(0,0,0,0.05), inset 0 1px 1px rgba(255,255,255,1), inset 0 -1px 1px rgba(255,255,255,0.4);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    position: relative;
    overflow: hidden;
    /* Optional: subtle inner highlight */
}

.stylescout-card::before {
    content: '';
    position: absolute;
    inset: 0;
    border-radius: 32px;
    padding: 2px;
    background: linear-gradient(135deg, rgba(255,255,255,0.8), rgba(255,255,255,0.1) 50%, rgba(255,255,255,0.6));
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor;
    mask-composite: exclude;
    pointer-events: none;
}

/* Background Animated Orbs for Liquid Glass to Refract */
.ios-orb {
    position: absolute;
    border-radius: 50%;
    filter: blur(80px);
    opacity: 0.6;
    z-index: -1;
    animation: orb-float 15s ease-in-out infinite alternate;
}
.ios-orb-1 { width: 500px; height: 500px; background: #ff9a9e; top: -10%; left: -10%; animation-delay: 0s; }
.ios-orb-2 { width: 600px; height: 600px; background: #fecfef; bottom: 10%; right: -10%; animation-delay: -5s; }
.ios-orb-3 { width: 400px; height: 400px; background: #a18cd1; top: 40%; left: 30%; animation-delay: -10s; }

@keyframes orb-float {
    0% { transform: translate(0, 0) scale(1); }
    33% { transform: translate(10%, -10%) scale(1.1); }
    66% { transform: translate(-5%, 15%) scale(0.9); }
    100% { transform: translate(-15%, -5%) scale(1.05); }
}
"""

css = re.sub(r'\.stylescout-card \{[^}]+\}', card_css.strip(), css, count=1)

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("iOS Glass CSS Injected.")
