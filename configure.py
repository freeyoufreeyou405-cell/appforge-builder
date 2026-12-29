import os, subprocess, urllib.request
from xml.sax.saxutils import escape
name = os.environ['APP_NAME'][:50]
url = os.environ['WEBSITE_URL']
open('app/src/main/res/values/strings.xml', 'w').write(
  '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
  f'  <string name="app_name">{escape(name).replace(chr(39), chr(92) + chr(39))}</string>\n'
  f'  <string name="start_url">{escape(url)}</string>\n</resources>\n')
sizes = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
try:
  req = urllib.request.Request(os.environ['ICON_URL'], headers={'User-Agent': 'Mozilla/5.0'})
  open('/tmp/icon_src', 'wb').write(urllib.request.urlopen(req, timeout=30).read())
  src = '/tmp/icon_src'
except Exception as e:
  print('icon download failed', e); src = None
for d, px in sizes.items():
  os.makedirs(f'app/src/main/res/mipmap-{d}', exist_ok=True)
  out = f'app/src/main/res/mipmap-{d}/ic_launcher.png'
  if src:
    r = subprocess.run(['convert', src + '[0]', '-resize', f'{px}x{px}^', '-gravity', 'center', '-extent', f'{px}x{px}', out])
    if r.returncode == 0: continue
  subprocess.run(['convert', '-size', f'{px}x{px}', 'xc:#2563eb', out], check=True)
