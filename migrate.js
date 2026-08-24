const fs = require('fs');
const path = require('path');

function migratePage(sourceHtmlPath, routeName) {
    console.log(`Migrating ${sourceHtmlPath} to /${routeName}`);
    if (!fs.existsSync(sourceHtmlPath)) {
        console.error(`File not found: ${sourceHtmlPath}`);
        return;
    }
    const content = fs.readFileSync(sourceHtmlPath, 'utf8');
    
    // Extract inline styles
    const styles = [];
    let styleMatch;
    const styleRegex = /<style[^>]*>([\s\S]*?)<\/style>/gi;
    while ((styleMatch = styleRegex.exec(content)) !== null) {
        styles.push(styleMatch[1]);
    }
    
    // Extract scripts
    const scripts = [];
    let scriptMatch;
    const scriptRegex = /<script[^>]*>([\s\S]*?)<\/script>/gi;
    while ((scriptMatch = scriptRegex.exec(content)) !== null) {
        if (scriptMatch[1].trim() !== '') {
            scripts.push(scriptMatch[1]);
        }
    }
    
    // Extract body content
    let bodyContent = '';
    const bodyRegex = /<body[^>]*>([\s\S]*?)<\/body>/i;
    const bodyMatch = bodyRegex.exec(content);
    if (bodyMatch) {
        bodyContent = bodyMatch[1];
        // Remove script tags from body content to avoid double injection/hydration issues
        bodyContent = bodyContent.replace(/<script[^>]*>[\s\S]*?<\/script>/gi, '');
    } else {
        // Fallback if no body tag
        bodyContent = content;
    }

    // Build the page.js component
    const pageJsContent = `
'use client';
import { useEffect, useState } from 'react';

export default function Page() {
    const [mounted, setMounted] = useState(false);

    useEffect(() => {
        setMounted(true);
        
        // Execute embedded scripts
        setTimeout(() => {
            try {
                ${scripts.join('\n\n')}
            } catch(e) {
                console.error("Error executing script:", e);
            }
        }, 100);
    }, []);

    if (!mounted) return null;

    return (
        <div style={{ width: '100vw', minHeight: '100vh' }}>
            <style dangerouslySetInnerHTML={{ __html: \`${styles.join('\n').replace(/`/g, '\\`').replace(/\$/g, '\\$')}\` }} />
            <div dangerouslySetInnerHTML={{ __html: \`${bodyContent.replace(/`/g, '\\`').replace(/\$/g, '\\$')}\` }} />
        </div>
    );
}
`;

    // Write to dest
    const destDir = path.join(__dirname, 'unravelld-next/src/app', routeName);
    if (!fs.existsSync(destDir)) fs.mkdirSync(destDir, { recursive: true });
    fs.writeFileSync(path.join(destDir, 'page.js'), pageJsContent);
}

// Ensure external CSS files are accessible in public
if (fs.existsSync('stylist.css')) {
    fs.copyFileSync('stylist.css', 'unravelld-next/public/stylist.css');
}

migratePage('stylist.html', 'chatbot');
migratePage('visual-search.html', 'visual-search');
migratePage('unravelld-next/public/auth.html', 'auth');
migratePage('unravelld-next/public/onboarding.html', 'onboarding');

// Update Home Page Links (index.html or src/app/page.js)
const homePagePath = 'unravelld-next/src/app/page.js';
if (fs.existsSync(homePagePath)) {
    let homeContent = fs.readFileSync(homePagePath, 'utf8');
    homeContent = homeContent.replace(/href="stylist\.html"/g, 'href="/chatbot"');
    homeContent = homeContent.replace(/>Visual Search<\/a>/g, 'href="/visual-search">Visual Search</a>');
    fs.writeFileSync(homePagePath, homeContent);
}

console.log("Migration complete.");
