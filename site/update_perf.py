import re

html_path = '/var/www/sciaticapeptides.com/html/index.html'
with open(html_path, 'r') as f:
    html = f.read()

html = html.replace('<video autoplay loop muted playsinline class="w-full h-auto max-h-[600px] object-cover">', '<video controls playsinline preload="metadata" class="w-full h-auto max-h-[600px] object-cover">')
html = html.replace('src="header-video.mp4"', 'src="header-video-opt.mp4"')

with open(html_path, 'w') as f:
    f.write(html)

nginx_path = '/etc/nginx/sites-available/sciaticapeptides.com'
with open(nginx_path, 'r') as f:
    config = f.read()

opt_block = """
    gzip on;
    gzip_vary on;
    gzip_min_length 1024;
    gzip_proxied expired no-cache no-store private auth;
    gzip_types text/plain text/css text/xml text/javascript application/x-javascript application/xml application/javascript;

    location ~* \.(jpg|jpeg|png|gif|ico|css|js|mp4|pdf)$ {
        expires 30d;
        add_header Cache-Control "public, no-transform";
    }
"""

if "gzip on;" not in config:
    config = config.replace('location / {', opt_block + '\n    location / {')
    with open(nginx_path, 'w') as f:
        f.write(config)

