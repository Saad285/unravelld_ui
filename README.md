# Unravelld Auth & Onboarding UI

This directory contains the standalone premium UI for the Authentication and Personal Dashboard (Onboarding) flows for the Unravelld web application.

## ?? Included Files

1. **\uth.html\**: The main authentication screen featuring the cinematic glassmorphism card, glowing neon borders, and floating 3D particle WebGL background.
2. **\onboarding.html\**: The 5-step personal dashboard wizard, featuring the interactive color wheels (iro.js), measurement sliders, and the Family Builder modal.
3. **\uth_particles.js\**: The WebGL shader engine that generates the floating neon dust particles in the background of the auth screen.
4. **\water_overlay.js\**: The WebGL fluid engine that captures the background video and applies chromatic aberration (RGB color splitting) and fluid ripple distortions on the onboarding screen.
5. **\uth-videos/\**: Directory containing the high-quality, cinematic background video loops (bg_1 to bg_7) that crossfade automatically behind the UI.

## ?? How to Use

Since these files run pure HTML, CSS (via inline variables), and raw WebGL/JavaScript, they have **zero dependencies** to run locally. 

Simply double-click \uth.html\ or \onboarding.html\ to open them in any modern browser. 
*(Note: Because they use WebGL and load local video textures, you may need to serve them via a local web server like \Live Server\ in VSCode or \python -m http.server\ if you encounter CORS issues loading the videos locally).*

## ✨ Design & Technical Features
- **Awwwards-Winning Aesthetic**: Uses a deeply cinematic dark theme (`#050505`) with highly refined glassmorphism cards.
- **Premium Glass Cards**: Darker gradient backgrounds, 80px saturation backdrop filters, deep inner shadows, and subtle borders for a high-end look against bright video backgrounds.
- **Interactive Color Selection**: Integrated with `iro.js` to provide beautiful, draggable color wheels for skin tone and style preferences.
- **Dynamic Age-Based Constraints**: Measurement inputs dynamically adjust their min/max values based on the user's age (covering 6 brackets from toddler to adult), ensuring realistic data collection.
- **Fluid Mechanics**: Custom-written GLSL shaders that perfectly simulate fluid refraction and chromatic aberration on the DOM.
- **Smart Video Caching**: Uses a `MutationObserver` to track the active background video, fixing WebGL texture freezing and ensuring buttery-smooth video transitions.
- **Logo-Free Cinematic Videos**: Background videos have been processed to remove watermarks while maintaining their full cinematic loop duration.
