import re

with open('d:/unravelld designs/stylist.html', 'r', encoding='utf-8') as f:
    html = f.read()

with open('d:/unravelld designs/stylist.css', 'r', encoding='utf-8') as f:
    css = f.read()

combined = html.replace('<link rel="stylesheet" href="stylist.css">', f'<style>\n{css}\n</style>')

with open('d:/unravelld designs/chatbot_complete_code.html', 'w', encoding='utf-8') as f:
    f.write(combined)
    
print("Combined successfully")
