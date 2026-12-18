import json
from collections import Counter, defaultdict
import mwparserfromhell


def analyse_templates(json_path="data/shaniapedia_pages.json"):
    with open(json_path, encoding="utf-8") as f:
        pages = json.load(f)

    template_count = Counter()               
    template_pages = defaultdict(list)      
    template_params = defaultdict(Counter)   

    for title, content in pages.items():
        wikicode = mwparserfromhell.parse(content)
        for template in wikicode.filter_templates(recursive=False):
            name = str(template.name).strip().lower()
            template_count[name] += 1
            template_pages[name].append(title)
            for param in template.params:
                template_params[name][str(param.name).strip()] += 1

    return template_count, template_pages, template_params


def main():
    counts, pages_by_template, params = analyse_templates()

    print(f"{len(counts)} templates différents\n")
    for name, n in counts.most_common():
        print(f"{name}: {n} utilisation(s), ex. {pages_by_template[name][:2]}")

    print("\n--- Paramètres par template ---")
    for name, n in counts.most_common():
        if n >= 3:
            print(f"\n{name} ({n}x)")
            for p, c in params[name].most_common():
                print(f"   {p}: {c}")

    with open("data/templates_analysis.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                name: {
                    "count": counts[name],
                    "pages": pages_by_template[name],
                    "params": dict(params[name]),
                }
                for name in counts
            },
            f, ensure_ascii=False, indent=2,
        )


if __name__ == "__main__":
    main()