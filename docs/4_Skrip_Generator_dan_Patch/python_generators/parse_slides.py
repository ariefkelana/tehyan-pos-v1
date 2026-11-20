import json

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

draft = data['page']['Pm']['E']['draft']
slides = draft['content']['A']
print(f"Number of slides: {len(slides)}")

# Let's inspect each slide and find all text elements
def extract_text(node):
    txts = []
    if isinstance(node, dict):
        # Look for text in text objects
        # In Canva elements, text often has 'text' or children
        for k, v in node.items():
            if k in ['text', 'rawText', 'item', 'content', 'value'] and isinstance(v, str):
                t = v.strip()
                if len(t) > 0 and not t.startswith('#') and not t.startswith('http'):
                    txts.append(t)
            else:
                txts.extend(extract_text(v))
    elif isinstance(node, list):
        for it in node:
            txts.extend(extract_text(it))
    return txts

for i, slide in enumerate(slides, 1):
    print(f"\n==================== SLIDE {i} ====================")
    slide_texts = extract_text(slide)
    # Also let's inspect the keys and structure of slide
    print("Slide keys:", list(slide.keys()) if isinstance(slide, dict) else type(slide))
    # Deduplicate while preserving order
    seen = set()
    cleaned = []
    for t in slide_texts:
        if t not in seen and len(t) > 1:
            seen.add(t)
            cleaned.append(t)
    print(f"Total text elements in slide {i}: {len(cleaned)}")
    for t in cleaned[:20]:
        print(f"  * {t}")
