import re
import json

with open('canva_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

m = re.search(r"window\['bootstrap'\]\s*=\s*JSON\.parse\('(.*?)'\);", html)
if m:
    raw_json_str = m.group(1)
    # Unescape JS string
    # Replace \x3d with =, \/ with /, etc.
    unescaped = raw_json_str.encode('utf-8').decode('unicode_escape')
    data = json.loads(unescaped)
    print("Parsed bootstrap JSON successfully! Keys:", list(data.keys()))
    with open('bootstrap.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Saved bootstrap.json")
else:
    print("Could not find window['bootstrap']")
