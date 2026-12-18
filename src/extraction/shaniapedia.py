import json
import mwclient


def connect_to_shaniapedia():
    site = mwclient.Site(
        "shania-twain.fandom.com",
        path="/",
        scheme="https",

        clients_useragent="SemanticWebProject/1.0 (william.goujon@etu.univ-st-etienne.Fr)",
    )
    site.get("query", meta="siteinfo")
    print("Successfully connected to Shaniapedia!")
    return site


def get_all_page_titles(site, namespace=0, include_redirects=False):

    redirects = "all" if include_redirects else "nonredirects"
    return [p.name for p in site.allpages(namespace=namespace, filterredir=redirects)]


def get_page(site, title):
    page = site.pages[title]
    if not page.exists:
        print(f"Page not found: {title}")
        return None
    return {"title": page.name, "content": page.text()}


def main():
    site = connect_to_shaniapedia()

    titles = get_all_page_titles(site)
    print(f"{len(titles)} pages trouvées")

    pages = {}
    for i, title in enumerate(titles, 1):
        page = get_page(site, title)
        if page:
            pages[title] = page["content"]
        if i % 20 == 0:
            print(f"{i}/{len(titles)}")

    with open("data/shaniapedia_pages.json", "w", encoding="utf-8") as f:
        json.dump(pages, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()