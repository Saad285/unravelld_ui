
'use client';
import { useEffect, useState } from 'react';

export default function Page() {
    const [mounted, setMounted] = useState(false);

    useEffect(() => {
        setMounted(true);
        
        // Execute embedded scripts
        setTimeout(() => {
            try {
                
        const grid = document.getElementById('masonry-grid');
        
        const images = [
            { src: 'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?q=80&w=600&auto=format&fit=crop', title: 'Crimson Fall', year: 2024 },
            { src: 'https://images.unsplash.com/photo-1490481651871-ab68de25d43d?q=80&w=600&auto=format&fit=crop', title: 'Vintage Velvet', year: 2023 },
            { src: 'https://images.unsplash.com/photo-1550614000-4b95d466f2fb?q=80&w=600&auto=format&fit=crop', title: 'Emerald Silk', year: 2024 },
            { src: 'https://images.unsplash.com/photo-1583391733956-6c78276477e2?q=80&w=600&auto=format&fit=crop', title: 'Urban Street', year: 2022 },
            { src: 'https://images.unsplash.com/photo-1605001011157-798889988b77?q=80&w=600&auto=format&fit=crop', title: 'Floral Tapestry', year: 2024 },
            { src: 'https://images.unsplash.com/photo-1574015974293-817f0ebebb74?q=80&w=600&auto=format&fit=crop', title: 'Minimalist White', year: 2021 },
            { src: 'https://images.unsplash.com/photo-1618244972963-dbee1a7edc95?q=80&w=600&auto=format&fit=crop', title: 'Architectural', year: 2023 },
            { src: 'https://images.unsplash.com/photo-1532453288672-3a27e9be9efd?q=80&w=600&auto=format&fit=crop', title: 'Woven Textures', year: 2024 },
            { src: 'https://images.unsplash.com/photo-1483985988355-763728e1935b?q=80&w=600&auto=format&fit=crop', title: 'Retail Display', year: 2022 },
            { src: 'https://images.unsplash.com/photo-1520006403909-838d6b92c22e?q=80&w=600&auto=format&fit=crop', title: 'Sapphire Lawn', year: 2024 },
            { src: 'https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?q=80&w=600&auto=format&fit=crop', title: 'Traditional Motif', year: 2023 },
            { src: 'https://images.unsplash.com/photo-1603808033192-082d6919d3e1?q=80&w=600&auto=format&fit=crop', title: 'Leather Craft', year: 2024 }
        ];

        function renderGrid() {
            const allImages = [...images, ...images].sort(() => 0.5 - Math.random());
            let html = '';
            
            allImages.forEach((img, index) => {
                const height = Math.floor(Math.random() * (500 - 300 + 1) + 300);
                const delay = (index % 8) * 0.1;

                html += `
                    <div class="card animate-in" style="animation-delay: ${delay}s;">
                        <div class="image-wrapper">
                            <img src="${img.src}" style="height: ${height}px;" alt="${img.title}" loading="lazy">
                            <div class="hover-actions">
                                <button class="action-btn">View Matches</button>
                            </div>
                        </div>
                        <div class="editorial-meta">
                            <span class="editorial-title">${img.title}</span>
                            <span class="editorial-year">(${img.year})</span>
                        </div>
                    </div>
                `;
            });
            grid.innerHTML = html;
        }

        // Modal Logic
        const modal = document.getElementById('upload-modal');
        const sidebar = document.getElementById('sidebar');
        const mainLayout = document.getElementById('main-layout');
        const sidebarImage = document.getElementById('sidebar-image');
        const uploadedWrapper = document.getElementById('uploaded-wrapper');
        const interactiveLoader = document.getElementById('interactive-loader');
        const loaderText = document.getElementById('loader-text');
        const floatingClose = document.getElementById('floating-close');

        // Initially render grid without animation for the default view
        renderGrid();
        grid.style.display = 'block';

        function openModal() {
            modal.classList.add('active');
        }

        function closeModal() {
            modal.classList.remove('active');
        }

        function triggerUpload() {
            closeModal();
            startVisualSearch('https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?q=80&w=600&auto=format&fit=crop');
        }

        function startVisualSearch(imgSrc) {
            // Setup split layout immediately
            sidebarImage.src = imgSrc;
            sidebar.classList.add('active');
            mainLayout.classList.add('split-active');
            
            // Check initial scroll position to show close button if already scrolled
            if (window.scrollY > 100) {
                floatingClose.classList.add('active');
            }
            
            // Hide grid, show loader
            grid.style.display = 'none';
            interactiveLoader.style.display = 'flex';
            
            // Start Image Scanning Animation
            uploadedWrapper.classList.add('scanning-active');

            // Interactive Text Animation
            const loadingPhrases = [
                "Extracting color palette...",
                "Analyzing fabric & textures...",
                "Mapping garment silhouette...",
                "Cross-referencing global archives..."
            ];
            
            let phase = 0;
            loaderText.innerText = "Analyzing image data...";
            
            const textInterval = setInterval(() => {
                if (phase < loadingPhrases.length) {
                    loaderText.style.opacity = 0;
                    setTimeout(() => {
                        loaderText.innerText = loadingPhrases[phase];
                        loaderText.style.opacity = 1;
                        phase++;
                    }, 400); // Wait for fade out
                }
            }, 1000);

            // Finish Loading Process
            setTimeout(() => {
                clearInterval(textInterval);
                
                // Stop loader & scanner
                interactiveLoader.style.display = 'none';
                uploadedWrapper.classList.remove('scanning-active');
                
                // Show grid and trigger staggered entrance animations
                grid.style.display = 'block';
                renderGrid(); 
            }, 4500); 
        }

        function closeSidebar() {
            sidebar.classList.remove('active');
            mainLayout.classList.remove('split-active');
            floatingClose.classList.remove('active'); // Hide sticky close button
            
            // Reset state
            uploadedWrapper.classList.remove('scanning-active');
            interactiveLoader.style.display = 'none';
            grid.style.display = 'block';
            
            // Re-render without entrance animations
            const cards = document.querySelectorAll('.card');
            cards.forEach(card => card.classList.remove('animate-in'));
        }

        // Scroll listener for floating close button
        window.addEventListener('scroll', () => {
            if (mainLayout.classList.contains('split-active')) {
                if (window.scrollY > 100) {
                    floatingClose.classList.add('active');
                } else {
                    floatingClose.classList.remove('active');
                }
            }
        });

        document.querySelectorAll('.chip').forEach(chip => {
            chip.addEventListener('click', function() {
                document.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
                this.classList.add('active');
            });
        });
    
            } catch(e) {
                console.error("Error executing script:", e);
            }
        }, 100);
    }, []);

    if (!mounted) return null;

    return (
        <div style={{ width: '100vw', minHeight: '100vh' }}>
            <style dangerouslySetInnerHTML={{ __html: `
        :root {
            --bg-color: #F3F1EB;
            --text-main: #111111;
            --text-muted: rgba(17, 17, 17, 0.5);
            --font-sans: 'Satoshi', -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
            --font-serif: 'Instrument Serif', serif;
            --accent: #eeb35c;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            background-color: var(--bg-color);
            color: var(--text-main);
            font-family: var(--font-sans);
            min-height: 100vh;
            overflow-x: hidden;
            display: flex;
            flex-direction: column;
            -webkit-font-smoothing: antialiased;
        }

        /* Nav & Search */
        header {
            position: sticky;
            top: 0;
            z-index: 100;
            background: rgba(243, 241, 235, 0.4); /* More transparent to show polar lights */
            backdrop-filter: blur(30px) saturate(150%);
            -webkit-backdrop-filter: blur(30px) saturate(150%);
            border-bottom: 1px solid rgba(0, 0, 0, 0.06);
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.03);
            padding: 1.2rem 2.5rem;
            display: flex;
            flex-direction: column;
            gap: 1.5rem;
            animation: slideDown 0.8s cubic-bezier(0.16, 1, 0.3, 1);
            overflow: hidden; /* Contain polar lights */
        }

        /* Polar Lights Background in Header */
        .polar-lights {
            position: absolute;
            inset: -50px;
            z-index: -1;
            pointer-events: none;
            opacity: 0.85;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .blob {
            position: absolute;
            border-radius: 50%;
            filter: blur(50px);
            animation: aurora 8s infinite alternate ease-in-out;
        }
        .blob-1 {
            width: 350px; height: 120px;
            background: rgba(255, 140, 0, 0.35); /* Orange/Amber */
            transform: translateX(-100px);
        }
        .blob-2 {
            width: 300px; height: 150px;
            background: rgba(0, 210, 255, 0.3); /* Cyan/Blue */
            transform: translateX(150px);
            animation-delay: -4s;
        }
        
        @keyframes aurora {
            0% { transform: translateX(-100px) scale(1) translateY(0); }
            100% { transform: translateX(50px) scale(1.3) translateY(20px); }
        }

        @keyframes slideDown {
            from { transform: translateY(-100%); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }

        .top-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: relative;
            z-index: 2;
        }

        .logo {
            font-size: 1.4rem;
            font-weight: 500;
            letter-spacing: -0.03em;
            display: flex;
            align-items: center;
            gap: 0.35rem;
            color: var(--text-main);
        }
        .logo em {
            font-family: var(--font-serif);
            font-style: italic;
            color: var(--text-muted);
            font-size: 1.5rem;
        }

        .search-container {
            flex: 1;
            max-width: 600px;
            margin: 0 3rem;
            position: relative;
        }

        .glass-search {
            width: 100%;
            border-radius: 100px;
            padding: 0.9rem 1.5rem 0.9rem 3.5rem;
            background: rgba(255, 255, 255, 0.4);
            border: 1px solid rgba(255, 255, 255, 0.9);
            color: var(--text-main);
            font-family: var(--font-sans);
            font-size: 0.9rem;
            font-weight: 500;
            letter-spacing: 0.2px;
            transition: all 0.4s cubic-bezier(0.25, 1, 0.5, 1);
            box-shadow: 0 4px 15px rgba(0,0,0,0.03), inset 0 2px 10px rgba(255,255,255,0.6);
            backdrop-filter: blur(15px);
        }

        .glass-search:focus {
            outline: none;
            background: rgba(255, 255, 255, 0.8);
            border-color: #fff;
            box-shadow: 0 8px 30px rgba(0,0,0,0.08), inset 0 2px 10px rgba(255,255,255,0.8);
        }
        
        .glass-search::placeholder { color: rgba(17, 17, 17, 0.4); font-weight: 400; }

        .search-icon {
            position: absolute;
            left: 1.5rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-muted);
            pointer-events: none;
        }

        .camera-btn {
            position: absolute;
            right: 0.5rem;
            top: 50%;
            transform: translateY(-50%);
            width: 36px;
            height: 36px;
            border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            cursor: pointer;
            transition: all 0.3s ease;
            color: var(--text-muted);
            background: transparent;
            border: none;
        }
        .camera-btn:hover {
            background: rgba(0,0,0,0.05);
            color: var(--text-main);
            transform: translateY(-50%) scale(1.1);
        }

        .right-actions { display: flex; gap: 1rem; align-items: center; position: relative; z-index: 2;}
        
        .profile-btn {
            width: 36px; height: 36px;
            border-radius: 50%;
            background: url('https://images.unsplash.com/photo-1534528741775-53994a69daeb?q=80&w=100&auto=format&fit=crop') center/cover;
            border: 1px solid rgba(0,0,0,0.1);
            cursor: pointer;
            filter: grayscale(100%);
            transition: filter 0.3s, transform 0.3s;
        }
        .profile-btn:hover { filter: grayscale(0%); transform: scale(1.05); }

        .categories {
            display: flex; gap: 1rem; overflow-x: auto; padding-bottom: 0.5rem;
            scrollbar-width: none; justify-content: center; position: relative; z-index: 2;
        }
        .categories::-webkit-scrollbar { display: none; }

        .chip {
            white-space: nowrap; font-size: 0.7rem; font-weight: 700;
            letter-spacing: 0.1em; text-transform: uppercase;
            cursor: pointer; transition: all 0.3s ease;
            color: var(--text-muted); padding: 0.6rem 1.2rem;
            border-radius: 100px; background: transparent; border: 1px solid transparent;
        }
        .chip:hover { color: var(--text-main); background: rgba(0,0,0,0.03); transform: translateY(-2px); }
        .chip.active { color: var(--text-main); background: rgba(0,0,0,0.05); }

        /* Floating Top Center Close Button (Active during Search) */
        .floating-close-btn {
            position: fixed;
            top: 180px;
            left: 50%;
            transform: translateX(-50%) translateY(-100px) scale(0.8);
            width: 48px;
            height: 48px;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(0, 0, 0, 0.08);
            box-shadow: 0 10px 30px rgba(0,0,0,0.15);
            z-index: 2000;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            color: #111;
            opacity: 0;
            pointer-events: none;
            transition: all 0.5s cubic-bezier(0.16, 1, 0.3, 1);
        }
        .floating-close-btn.active {
            transform: translateX(-50%) translateY(0) scale(1);
            opacity: 1;
            pointer-events: all;
        }
        .floating-close-btn:hover {
            background: #fff;
            transform: translateX(-50%) translateY(0) scale(1.1);
            box-shadow: 0 15px 40px rgba(0,0,0,0.2);
        }


        /* Layout */
        .main-layout { display: flex; flex: 1; width: 100%; transition: all 0.6s cubic-bezier(0.16, 1, 0.3, 1); position: relative; }

        /* Sidebar Glass */
        .sidebar {
            width: 0; opacity: 0; overflow: hidden;
            transition: all 0.8s cubic-bezier(0.16, 1, 0.3, 1);
            border-right: 1px solid rgba(255,255,255,0.8);
            display: flex; flex-direction: column; position: relative;
            background: rgba(255,255,255,0.5);
            backdrop-filter: blur(24px) saturate(150%);
            -webkit-backdrop-filter: blur(24px) saturate(150%);
            box-shadow: 10px 0 30px rgba(0,0,0,0.02);
            transform: translateX(-50px);
        }

        .sidebar.active { width: 480px; opacity: 1; padding: 3rem; transform: translateX(0); }

        .close-sidebar {
            position: absolute; top: 2rem; left: 2rem;
            width: 36px; height: 36px; border-radius: 50%;
            background: rgba(255,255,255,0.8); border: 1px solid rgba(255,255,255,1);
            color: var(--text-main); cursor: pointer;
            display: flex; align-items: center; justify-content: center; z-index: 10;
            transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
            box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        }
        .close-sidebar:hover { background: #fff; transform: scale(1.1) rotate(90deg); }

        /* Scanning Animation Container */
        .uploaded-wrapper {
            position: relative; width: 100%; border-radius: 12px; overflow: hidden;
            margin-top: 3rem; box-shadow: 0 15px 40px rgba(0,0,0,0.15); border: 1px solid rgba(255,255,255,0.5);
            background: #fff;
        }
        .uploaded-wrapper img { width: 100%; display: block; opacity: 1; transition: opacity 0.5s; }
        
        .scanning-active img { filter: grayscale(20%) brightness(0.9); }
        
        .scanner-overlay {
            position: absolute; inset: 0;
            background: linear-gradient(to bottom, rgba(255,255,255,0) 0%, rgba(255,255,255,0.3) 50%, rgba(255,255,255,0) 100%);
            background-size: 100% 200%;
            animation: scanGradient 2s ease infinite;
            pointer-events: none;
            display: none;
            z-index: 2;
        }
        .scanner-line {
            position: absolute; top: 0; left: 0; right: 0; height: 1.5px;
            background: var(--text-main); 
            box-shadow: 0 0 10px rgba(0,0,0,0.2), 0 0 20px rgba(255,255,255,0.8);
            animation: scanLine 2s ease-in-out infinite;
            display: none;
            z-index: 3;
        }

        .scanning-active .scanner-overlay,
        .scanning-active .scanner-line {
            display: block;
        }

        @keyframes scanLine { 
            0% { top: -5%; } 
            50% { top: 105%; }
            100% { top: -5%; }
        }
        @keyframes scanGradient { 
            0% { background-position: 0% -100%; } 
            50% { background-position: 0% 100%; } 
            100% { background-position: 0% -100%; } 
        }

        .sidebar-meta { margin-top: 2.5rem; }
        .sidebar-meta h3 { font-family: var(--font-sans); font-size: 2.2rem; font-weight: 600; letter-spacing: -0.03em; margin-bottom: 0.8rem; }
        .sidebar-meta p { color: var(--text-muted); font-size: 0.9rem; line-height: 1.6; font-weight: 500; }

        /* Masonry Grid */
        .grid-container {
            flex: 1; padding: 4rem; columns: 4 280px; column-gap: 2.5rem; 
            transition: all 0.6s cubic-bezier(0.16, 1, 0.3, 1);
        }
        
        .main-layout.split-active .grid-container { columns: 3 250px; padding: 4rem 3rem; }

        /* Interactive Loader in Main Area */
        .interactive-loader {
            position: absolute;
            inset: 0;
            display: none;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 2rem;
            z-index: 10;
        }
        
        .loader-spinner {
            width: 60px; height: 60px;
            border: 2px solid rgba(0,0,0,0.05);
            border-top-color: var(--text-main);
            border-radius: 50%;
            animation: spin 1s cubic-bezier(0.16, 1, 0.3, 1) infinite;
        }
        @keyframes spin { 100% { transform: rotate(360deg); } }

        .loader-text {
            font-size: 1.4rem;
            font-weight: 500;
            letter-spacing: -0.02em;
            color: var(--text-main);
            opacity: 1;
            transition: opacity 0.4s ease;
            text-align: center;
        }

        /* Cards & Entrance Animation */
        .card {
            break-inside: avoid; margin-bottom: 3.5rem; border-radius: 12px;
            background: rgba(255, 255, 255, 0.4); border: 1px solid rgba(255, 255, 255, 0.8);
            box-shadow: 0 8px 30px rgba(0,0,0,0.04), inset 0 1px 0 rgba(255,255,255,0.6);
            backdrop-filter: blur(12px) saturate(120%); -webkit-backdrop-filter: blur(12px) saturate(120%);
            overflow: hidden; display: flex; flex-direction: column; cursor: pointer;
            transition: transform 0.6s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.6s;
            opacity: 0;
            transform: translateY(60px) scale(0.95);
        }
        
        .card.animate-in {
            animation: fadeUp 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        }

        @keyframes fadeUp {
            to { opacity: 1; transform: translateY(0) scale(1); }
        }

        .card:hover { transform: translateY(-8px) scale(1.02); box-shadow: 0 20px 50px rgba(0,0,0,0.1); z-index: 2; }

        .image-wrapper { position: relative; overflow: hidden; }
        .image-wrapper img { width: 100%; display: block; object-fit: cover; transition: transform 0.8s cubic-bezier(0.16, 1, 0.3, 1), filter 0.8s; }
        .card:hover .image-wrapper img { transform: scale(1.05); filter: brightness(0.9); }

        .editorial-meta {
            display: flex; justify-content: space-between; align-items: center;
            padding: 1.2rem 1.5rem; border-top: 1px solid rgba(255,255,255,0.8); background: rgba(255,255,255,0.6);
        }

        .editorial-title { font-size: 11px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: var(--text-main); }
        .editorial-year { font-size: 13px; color: var(--text-muted); font-family: var(--font-serif); font-style: italic; }

        .hover-actions {
            position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
            opacity: 0; transition: opacity 0.4s; background: rgba(243, 241, 235, 0.1); backdrop-filter: blur(2px);
        }
        .card:hover .hover-actions { opacity: 1; }

        .action-btn {
            background: rgba(255,255,255,0.95); border: 1px solid rgba(0,0,0,0.1); color: #111;
            padding: 0.8rem 1.5rem; border-radius: 100px; font-size: 0.8rem; font-weight: 700;
            box-shadow: 0 10px 20px rgba(0,0,0,0.1); transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1), background 0.4s; cursor: pointer;
            transform: translateY(20px);
        }
        .card:hover .action-btn { transform: translateY(0); }
        .action-btn:hover { transform: scale(1.08) translateY(0); background: #fff; }

        /* Modal Overlays */
        .modal-overlay {
            position: fixed; inset: 0; background: rgba(243, 241, 235, 0.6);
            backdrop-filter: blur(15px); -webkit-backdrop-filter: blur(15px); z-index: 1000;
            display: flex; align-items: center; justify-content: center; opacity: 0; pointer-events: none; transition: opacity 0.5s ease;
        }
        .modal-overlay.active { opacity: 1; pointer-events: all; }

        .upload-modal {
            width: 100%; max-width: 500px; border-radius: 24px; padding: 3rem;
            background: rgba(255,255,255,0.85); border: 1px solid rgba(255,255,255,1);
            box-shadow: 0 30px 80px rgba(0,0,0,0.15), inset 0 2px 5px rgba(255,255,255,0.5);
            backdrop-filter: blur(30px) saturate(150%);
            transform: translateY(40px) scale(0.95) rotateX(10deg);
            opacity: 0;
            transition: all 0.6s cubic-bezier(0.16, 1, 0.3, 1);
        }
        
        .modal-overlay.active .upload-modal { transform: translateY(0) scale(1) rotateX(0deg); opacity: 1; }

        .modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 2.5rem; }
        .modal-header h2 { font-family: var(--font-sans); font-size: 2.2rem; font-weight: 600; letter-spacing: -0.03em; color: var(--text-main); }

        .close-modal {
            background: rgba(0,0,0,0.03); border: 1px solid rgba(0,0,0,0.05); color: var(--text-muted);
            width: 32px; height: 32px; border-radius: 50%; font-size: 1rem; cursor: pointer;
            transition: all 0.3s; display: flex; align-items: center; justify-content: center;
        }
        .close-modal:hover { color: var(--text-main); background: rgba(0,0,0,0.08); transform: rotate(90deg); }

        .drop-area {
            border: 1px dashed rgba(0,0,0,0.2); border-radius: 12px; height: 250px;
            display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 1.5rem;
            cursor: pointer; transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1); background: rgba(0,0,0,0.01);
        }
        .drop-area:hover { border-color: rgba(0,0,0,0.4); background: rgba(0,0,0,0.03); transform: scale(1.02); }

        .upload-icon { color: var(--text-muted); transition: color 0.3s, transform 0.3s; }
        .drop-area:hover .upload-icon { color: var(--text-main); transform: translateY(-5px); }

    ` }} />
            <div dangerouslySetInnerHTML={{ __html: `

    <!-- Sticky Floating Close Button for Visual Search Context -->
    <button class="floating-close-btn" id="floating-close" onclick="closeSidebar()">
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
    </button>

    <header>
        <!-- Polar Lights Aurora Effect -->
        <div class="polar-lights">
            <div class="blob blob-1"></div>
            <div class="blob blob-2"></div>
        </div>

        <div class="top-row">
            <div class="logo">unravelld <em>intelligence</em></div>
            
            <div class="search-container">
                <svg class="search-icon" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
                <input type="text" class="glass-search" placeholder="Search aesthetics, concepts, or upload an image...">
                <button class="camera-btn" onclick="openModal()">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"></path><circle cx="12" cy="13" r="4"></circle></svg>
                </button>
            </div>

            <div class="right-actions">
                <div class="profile-btn"></div>
            </div>
        </div>

        <div class="categories">
            <div class="chip active">ALL PROJECTS</div>
            <div class="chip">EDITORIAL</div>
            <div class="chip">STREETWEAR</div>
            <div class="chip">BRIDAL COUTURE</div>
            <div class="chip">ARCHIVAL</div>
            <div class="chip">ACCESSORIES</div>
        </div>
    </header>

    <div class="main-layout" id="main-layout">
        <!-- Split Sidebar -->
        <aside class="sidebar" id="sidebar">
            <button class="close-sidebar" onclick="closeSidebar()">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
            </button>
            <div class="sidebar-meta">
                <h3>Visual Matches</h3>
                <p>Analyzing textures, cuts, and color palettes from your image to find exact matches across top brands.</p>
            </div>
            
            <div class="uploaded-wrapper" id="uploaded-wrapper">
                <img id="sidebar-image" src="" alt="Uploaded source">
                <!-- Advanced Scanner -->
                <div class="scanner-overlay"></div>
                <div class="scanner-line"></div>
            </div>
        </aside>

        <!-- Main Workspace Area -->
        <main style="position: relative; flex: 1;">
            
            <!-- Interactive Loading State -->
            <div class="interactive-loader" id="interactive-loader">
                <div class="loader-spinner"></div>
                <div class="loader-text" id="loader-text">Analyzing image data...</div>
            </div>

            <!-- Masonry Grid -->
            <div class="grid-container" id="masonry-grid" style="display: none;">
                <!-- Cards injected via JS -->
            </div>
            
        </main>
    </div>

    <!-- Upload Modal -->
    <div class="modal-overlay" id="upload-modal">
        <div class="upload-modal">
            <div class="modal-header">
                <h2>Upload Image</h2>
                <button class="close-modal" onclick="closeModal()">
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
                </button>
            </div>
            
            <div class="drop-area" id="drop-area" onclick="triggerUpload()">
                <svg class="upload-icon" xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>
                <p style="color: rgba(17,17,17,0.5); font-size: 0.9rem; font-weight: 500;">Click or drag and drop</p>
            </div>
        </div>
    </div>

    
` }} />
        </div>
    );
}
