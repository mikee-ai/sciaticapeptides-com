import re

html_path = '/var/www/sciaticapeptides.com/html/index.html'
with open(html_path, 'r') as f:
    html = f.read()

favicon_tag = '<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🦴</text></svg>">'

if '<link rel="icon"' not in html:
    html = html.replace('</head>', f'    {favicon_tag}\n</head>')
    with open(html_path, 'w') as f:
        f.write(html)
        print("Favicon added!")
else:
    print("Favicon already exists.")
