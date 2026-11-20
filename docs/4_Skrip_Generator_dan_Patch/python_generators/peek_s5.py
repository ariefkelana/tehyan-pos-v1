import re

with open('canva_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
s5 = scripts[5]

# Print first 2000 chars of s5
print("Start of Script 5:")
print(s5[:1000])

print("\n--- End of Script 5 ---")
print(s5[-1000:])
