import json

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("Page keys:", list(data.get('page', {}).keys()))

# Recursively find any text or titles
def find_strings(obj, max_depth=10, depth=0):
    if depth > max_depth:
        return []
    res = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and len(v) > 3:
                res.append((k, v))
            elif isinstance(v, (dict, list)):
                res.extend(find_strings(v, max_depth, depth + 1))
    elif isinstance(obj, list):
        for item in obj:
            if isinstance(item, str) and len(item) > 3:
                res.append(('item', item))
            elif isinstance(item, (dict, list)):
                res.extend(find_strings(item, max_depth, depth + 1))
    return res

strings = find_strings(data.get('page', {}))
print(f"Total strings found in page: {len(strings)}")
for k, v in strings[:50]:
    if not v.startswith('http') and not v.startswith('AAG') and not v.startswith('AAH'):
        print(f"  [{k}] {v}")
