import re

html_path = '/var/www/sciaticapeptides.com/html/index.html'
with open(html_path, 'r') as f:
    html = f.read()

# Remove navigation links
nav_links_pattern = r'<div class="flex items-center gap-9">\s*<a[^>]*>Health News</a>\s*<a[^>]*>Research</a>\s*<a[^>]*>About</a>\s*</div>'
html = re.sub(nav_links_pattern, '<div class="flex items-center gap-9"></div>', html)

with open(html_path, 'w') as f:
    f.write(html)
