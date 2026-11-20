import json
import re

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Let's see how Canva structures slides (pages)
# Usually inside 'page' there is a document model with pages/sheets/elements
def walk(obj, path=""):
    results = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            curr_path = f"{path}.{k}" if path else k
            if k in ['text', 'item', 'D', 'N', 'val', 'title'] and isinstance(v, str):
                if len(v.strip()) > 1 and not re.match(r'^[A-Za-z0-9_-]{15,}$', v):
                    results.append((curr_path, v.strip()))
            results.extend(walk(v, curr_path))
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            curr_path = f"{path}[{idx}]"
            if isinstance(item, str):
                if len(item.strip()) > 1 and not re.match(r'^[A-Za-z0-9_-]{15,}$', item):
                    results.append((curr_path, item.strip()))
            results.extend(walk(item, curr_path))
    return results

all_strings = walk(data.get('page', {}))

with open('canva_slides_extracted.txt', 'w', encoding='utf-8') as out:
    for p, val in all_strings:
        # filter out CSS or technical codes
        if any(bad in val for bad in ['M0 0H', 'px', 'calc(', 'rgba(', 'rgb(']):
            continue
        out.write(f"{p} ::: {val}\n")

print(f"Extracted {len(all_strings)} string items to canva_slides_extracted.txt")
