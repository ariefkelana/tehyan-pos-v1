import re
import json

with open('canva_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
s5 = scripts[5]

print("Script 5 length:", len(s5))

# Let's search for JSON structures or text strings inside s5
# Canva often embeds state in JSON or JS object
# Let's see how strings or text elements are formatted
texts = re.findall(r'"text":\s*"([^"]+)"', s5)
print(f"Found {len(texts)} instances of \"text\": \"...\"")
if texts:
    for t in texts[:20]:
        print("  text:", t)

# Search for Indonesian words or phrases
words = re.findall(r'[\w\s]{5,}', s5)
indo_keywords = ['kelompok', 'tehyan', 'kedai', 'laporan', 'bab', 'latar', 'rumusan', 'tujuan', 'diagram', 'use case', 'actor', 'dimas', 'ryan']
found_phrases = set()
for m in re.finditer(r'"([^"\\]{4,100})"', s5):
    val = m.group(1)
    if any(k in val.lower() for k in indo_keywords):
        found_phrases.add(val)

print(f"\nFound {len(found_phrases)} phrases matching project keywords:")
for p in sorted(found_phrases):
    print("  *", p)
