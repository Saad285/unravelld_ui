with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'r', encoding='utf-8') as f:
    css = f.read()

responsive_alive_css = """

/* ==========================================================================
   ALIVE MICRO-INTERACTIONS & HOVER EFFECTS
   ========================================================================== */

/* Brand logos glow on hover */
.brand-logo {
    transition: opacity 0.4s ease, transform 0.4s var(--ease-out), text-shadow 0.4s ease;
    cursor: pointer;
}
.brand-logo:hover {
    opacity: 1 !important;
    transform: scale(1.1);
    text-shadow: 0 0 30px rgba(255,255,255,0.5);
}

/* Expertise cards breathe and tilt on hover */
.exp-card {
    transition: transform 0.5s var(--ease-out), box-shadow 0.5s ease;
    cursor: pointer;
}
.exp-card:hover {
    transform: translateY(-12px) scale(1.02);
    box-shadow: 0 30px 60px rgba(0,0,0,0.15);
}
.exp-card .exp-list li {
    transition: transform 0.3s var(--ease-out), opacity 0.3s ease;
}
.exp-card:hover .exp-list li {
    transform: translateX(8px);
}
.exp-card:hover .exp-list li:nth-child(1) { transition-delay: 0.05s; }
.exp-card:hover .exp-list li:nth-child(2) { transition-delay: 0.1s; }
.exp-card:hover .exp-list li:nth-child(3) { transition-delay: 0.15s; }
.exp-card:hover .exp-list li:nth-child(4) { transition-delay: 0.2s; }
.exp-card:hover .exp-list li:nth-child(5) { transition-delay: 0.25s; }

/* Stylescout glass cards alive hover */
.stylescout-card {
    transition: transform 0.5s var(--ease-out), box-shadow 0.5s ease, border-color 0.3s ease !important;
}
.stylescout-card:hover {
    transform: translateY(-10px) scale(1.03) !important;
    box-shadow: 0 30px 80px rgba(0,0,0,0.1), inset 0 1px 2px rgba(255,255,255,1) !important;
    border-color: rgba(255,255,255,0.8) !important;
}

/* Footer CTA pulse */
.footer-title {
    transition: text-shadow 0.5s ease;
}
.lusion-footer-section:hover .footer-title {
    text-shadow: 0 0 80px rgba(255,255,255,0.3);
}

/* Scroll indicator bounce */
.lusion-scroll-indicator {
    animation: bounce-down 2s ease-in-out infinite;
}
@keyframes bounce-down {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(12px); }
}

/* Brands title reveal shimmer */
.brands-title {
    background: linear-gradient(90deg, #fff 0%, #fff 40%, rgba(255,255,255,0.4) 50%, #fff 60%, #fff 100%);
    background-size: 200% 100%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 4s ease-in-out infinite;
}
@keyframes shimmer {
    0% { background-position: 200% 0; }
    100% { background-position: -200% 0; }
}

/* Lusion tag pulse dot */
.lusion-tag::before {
    content: '';
    display: inline-block;
    width: 6px;
    height: 6px;
    background: currentColor;
    border-radius: 50%;
    margin-right: 8px;
    vertical-align: middle;
    animation: pulse-dot 2s ease-in-out infinite;
}
@keyframes pulse-dot {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.4; transform: scale(0.6); }
}

/* ==========================================================================
   RESPONSIVE: TABLET (max-width: 1024px)
   ========================================================================== */
@media (max-width: 1024px) {
    /* Brands Section */
    .brands-header {
        flex-direction: column;
        gap: 1.5rem;
        margin-bottom: 4rem;
    }
    .brands-title { font-size: 2.8rem; }
    .brands-subtitle { text-align: left; }
    .brand-logo { font-size: 1.8rem; }
    .brands-marquee { gap: 3rem; padding-right: 3rem; }
    .lusion-brands-section { padding: 5rem 1.5rem; }

    /* Expertise Section */
    .expertise-header {
        flex-direction: column;
        gap: 1rem;
        padding: 0 2rem;
    }
    .expertise-desc { text-align: left; }
    .expertise-title-moving { font-size: 20vw; }
    .expertise-cards-grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 1.5rem;
    }
    .expertise-content-wrap { padding: 2rem; }
    .exp-card { min-height: 350px; padding: 2rem 1.5rem; }
    .expertise-anim-line { stroke-width: 25px; }

    /* Footer */
    .footer-title { font-size: 5rem; }
    .footer-tag { font-size: 0.75rem; }

    /* Lusion hero */
    .lusion-main-title { font-size: 6vw !important; }
    .lusion-sec-title { font-size: 4vw !important; }
}

/* ==========================================================================
   RESPONSIVE: MOBILE (max-width: 768px)
   ========================================================================== */
@media (max-width: 768px) {
    /* Disable custom cursor on touch */
    body { cursor: auto; }
    .cursor, .cursor-follower { display: none !important; }

    /* Brands Section */
    .brands-title { font-size: 2rem; }
    .brand-logo { font-size: 1.4rem; }
    .brands-marquee { gap: 2rem; padding-right: 2rem; }
    .lusion-brands-section { padding: 4rem 1rem; }

    /* Expertise Section */
    .expertise-cards-grid {
        grid-template-columns: 1fr;
        gap: 1.2rem;
    }
    .expertise-title-moving { font-size: 25vw; }
    .exp-card {
        min-height: auto;
        padding: 2rem 1.5rem;
        border-radius: 16px;
    }
    .exp-title { font-size: 1.2rem; margin-bottom: 1rem; }
    .exp-title-inverted { font-size: 1.5rem; margin-top: 1.5rem; }
    .expertise-content-wrap { padding: 1.5rem; }
    .expertise-anim-line { stroke-width: 15px; }

    /* Footer */
    .footer-title { font-size: 3rem; }
    .lusion-footer-section { height: 80vh; }

    /* Lusion Hero Content */
    .lusion-hero-content {
        flex-direction: column !important;
        gap: 2rem !important;
        padding: 0 1rem !important;
    }
    .lusion-text-left, .lusion-text-right {
        width: 100% !important;
        text-align: center !important;
    }
    .lusion-main-title { font-size: 12vw !important; }
    .lusion-sec-title { font-size: 8vw !important; }
    .lusion-serif-italic { font-size: 5vw !important; }
    .lusion-sub-text { font-size: 3vw !important; }
    
    /* Stylescout cards */
    .stylescout-cards-grid {
        grid-template-columns: 1fr !important;
        gap: 1.5rem;
    }
    .stylescout-content-wrap { padding: 4rem 1rem; }

    /* Lusion cards grid */
    .lusion-cards-stage .lusion-cards-grid {
        grid-template-columns: 1fr !important;
    }
}

/* ==========================================================================
   RESPONSIVE: SMALL MOBILE (max-width: 480px)
   ========================================================================== */
@media (max-width: 480px) {
    .brands-title { font-size: 1.6rem; }
    .brand-logo { font-size: 1.1rem; }

    .expertise-title-moving { font-size: 30vw; }
    .exp-card { padding: 1.5rem 1rem; }

    .footer-title { font-size: 2.2rem; }
    .footer-tag { font-size: 0.7rem; }

    .lusion-main-title { font-size: 14vw !important; }
    .lusion-sec-title { font-size: 10vw !important; }

    .stylescout-content-wrap { padding: 3rem 0.75rem; }
}
"""

css += responsive_alive_css

with open('d:/unravelld designs/unravelld-next/src/app/globals.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Responsive + Alive CSS injected!")
