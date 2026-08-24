import re

def create_next_page():
    with open('d:\\unravelld designs\\index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Extract contents inside <body> </body>
    body_match = re.search(r'<body>(.*?)</body>', html, re.DOTALL)
    if not body_match:
        print("Could not find body tag")
        return
    body_content = body_match.group(1)
    
    # Remove script tags from the body
    body_content = re.sub(r'<script.*?>.*?</script>', '', body_content, flags=re.DOTALL)
    
    # Escape backticks and ${} for JS template literals
    body_content = body_content.replace('`', '\\`').replace('${', '\\${')

    jsx = f"""'use client';
import {{ useEffect, useState }} from 'react';

export default function Page() {{
    const [mounted, setMounted] = useState(false);

    useEffect(() => {{
        setMounted(true);
        
        // Ensure DOM is fully injected, then load the vanilla physics scripts
        setTimeout(() => {{
            const loadScript = (src, type = 'text/javascript') => {{
                return new Promise((resolve) => {{
                    // Prevent duplicate injections on fast refresh
                    if (document.querySelector(`script[src="${{src}}"]`)) {{
                        resolve();
                        return;
                    }}
                    const script = document.createElement('script');
                    script.src = src;
                    script.type = type;
                    script.onload = resolve;
                    document.body.appendChild(script);
                }});
            }};

            loadScript('/script.js').then(() => {{
                loadScript('/textShatter.js', 'module');
            }});
        }}, 100);
    }}, []);

    if (!mounted) return <div style={{{{ width: '100vw', height: '100vh', background: 'var(--bg-color)' }}}} />;

    return (
        <div dangerouslySetInnerHTML={{{{ __html: `{body_content}` }}}} />
    );
}}
"""
    with open('d:\\unravelld designs\\unravelld-next\\src\\app\\page.js', 'w', encoding='utf-8') as f:
        f.write(jsx)
        
    print("Client Component dangerouslySetInnerHTML conversion complete!")

create_next_page()
