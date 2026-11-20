import json

with open('bootstrap.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

draft = data['page']['Pm']['E']['draft']
slides = draft['content']['A']

print(f"Total slides: {len(slides)}")

def extract_canva_text(element):
    results = []
    # In Canva element:
    # element['a']['C']['A'] is a list of strings
    if isinstance(element, dict):
        if 'a' in element and isinstance(element['a'], dict):
            a_dict = element['a']
            if 'C' in a_dict and isinstance(a_dict['C'], dict):
                c_dict = a_dict['C']
                if 'A' in c_dict and isinstance(c_dict['A'], list):
                    for item in c_dict['A']:
                        if isinstance(item, str):
                            t = item.strip()
                            if t:
                                results.append(t)
        # Also traverse recursively if there are children / groups
        for k, v in element.items():
            if k not in ['a']:  # already handled
                if isinstance(v, (dict, list)):
                    results.extend(extract_canva_text(v))
    elif isinstance(element, list):
        for item in element:
            results.extend(extract_canva_text(item))
    return results

output_lines = []
for idx, slide in enumerate(slides, 1):
    output_lines.append(f"\n========================================================")
    output_lines.append(f"SLIDE {idx}")
    output_lines.append(f"========================================================")
    
    # Check if slide has elements
    elements = slide.get('E', [])
    slide_texts = []
    for el in elements:
        t_list = extract_canva_text(el)
        if t_list:
            slide_texts.append(" ".join(t_list))
    
    if not slide_texts:
        output_lines.append("(Tidak ada teks terdeteksi atau hanya gambar/vektor)")
    else:
        for t in slide_texts:
            output_lines.append(f"- {t}")

result_text = "\n".join(output_lines)
with open('canva_all_slides_parsed.txt', 'w', encoding='utf-8') as f:
    f.write(result_text)

print("Saved canva_all_slides_parsed.txt! Check size:", len(result_text))
