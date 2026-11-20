import json
import re

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Let's inspect the top-level keys inside data['page']
page_dict = data.get('page', {})
print("Top-level keys in data['page']:", list(page_dict.keys()))

# In Canva, there is often a list of pages/sheets. Let's find where pages are stored.
# Let's search for lists or dicts that have length > 1 and represent pages/slides
def inspect_containers(d, path=""):
    if isinstance(d, dict):
        for k, v in d.items():
            curr = f"{path}.{k}" if path else k
            if isinstance(v, list) and len(v) > 2:
                print(f"Container list: {curr} (len={len(v)})")
            elif isinstance(v, dict) and len(v) > 5:
                print(f"Container dict: {curr} (len={len(v)})")
            inspect_containers(v, curr)

inspect_containers(page_dict)
