import json

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

draft = data['page']['Pm']['E']['draft']
slides = draft['content']['A']

for i, slide in enumerate(slides, 1):
    elements = slide.get('E', [])
    images = []
    for el in elements:
        # Check if element is an image
        # In Canva, images often have type 'I' or media id
        if el.get('A?') == 'I' or 'media' in el or 'image' in str(el).lower():
            images.append(el.get('_', 'unknown'))
    print(f"Slide {i}: {len(elements)} elements, {len(images)} image/graphic elements")
