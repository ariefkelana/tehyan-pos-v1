import json
import re

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Let's search all keys and values in data['page'] for anything that looks like slide content or Indonesian text
def extract_text_nodes(obj):
    texts = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str):
                # Filter out hashes, ids, urls, hex colors
                if len(v) > 3 and not re.match(r'^[A-Za-z0-9_-]{10,}$', v) and not v.startswith('#') and not v.startswith('http'):
                    texts.append((k, v))
            else:
                texts.extend(extract_text_nodes(v))
    elif isinstance(obj, list):
        for item in obj:
            if isinstance(item, str):
                if len(item) > 3 and not re.match(r'^[A-Za-z0-9_-]{10,}$', item) and not item.startswith('#') and not item.startswith('http'):
                    texts.append(('item', item))
            else:
                texts.extend(extract_text_nodes(item))
    return texts

all_texts = extract_text_nodes(data.get('page', {}))
print(f"Total candidate texts: {len(all_texts)}")

# Filter for readable texts
meaningful = []
for k, v in all_texts:
    v_clean = v.strip()
    if any(c in 'aiueoAIUEO ' for c in v_clean) and len(v_clean) > 4:
        # exclude common technical tokens
        if not any(token in v_clean for token in ['EXPIRING', 'content_updated', 'DEFAULT', 'EXTENSION']):
            meaningful.append((k, v_clean))

print(f"Meaningful texts: {len(meaningful)}")
for k, v in meaningful[:100]:
    print(f"[{k}] {v}")
