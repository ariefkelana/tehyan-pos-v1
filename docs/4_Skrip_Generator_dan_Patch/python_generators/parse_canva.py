import urllib.request
import re
import json

url = 'https://www.canva.com/design/DAHXwAjSP6U/cCkQ0AdkHYaU1gJbrlrX6w/edit'
req = urllib.request.Request(
    url, 
    headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9,id;q=0.8',
    }
)

with urllib.request.urlopen(req) as resp:
    html = resp.read().decode('utf-8', errors='ignore')

with open('canva_raw.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved canva_raw.html, size:", len(html))

# Let's search for JSON data in script tags
scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
print("Total scripts found:", len(scripts))

for i, s in enumerate(scripts):
    if len(s) > 1000:
        print(f"Script {i}: length {len(s)}")
        # Check if contains strings of interest
        keywords = ['Kelompok', 'TehYan', 'Laporan', 'slide', 'title', 'subtitle', 'DAHXwAjSP6U']
        found = [k for k in keywords if k.lower() in s.lower()]
        if found:
            print(f"  Keywords in script {i}: {found}")
            # Try to see if there's any window.__INITIAL_STATE__ or similar
            var_matches = re.findall(r'window\.[A-Za-z0-9_]+\s*=', s)
            print(f"  Global variables in script {i}: {var_matches[:5]}")
