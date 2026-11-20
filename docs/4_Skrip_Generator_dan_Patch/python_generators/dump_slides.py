import json

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

draft = data['page']['Pm']['E']['draft']
slides = draft['content']['A']

with open('slide_1_dump.json', 'w', encoding='utf-8') as f:
    json.dump(slides[0], f, indent=2, ensure_ascii=False)

with open('slide_2_dump.json', 'w', encoding='utf-8') as f:
    json.dump(slides[1], f, indent=2, ensure_ascii=False)

print("Saved slide_1_dump.json and slide_2_dump.json")
