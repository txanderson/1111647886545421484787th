#!/usr/bin/env python3
"""
Aplica a foto principal (para o Google mostrar a miniatura nos resultados)
em TODAS as páginas do site: home, terapia-de-casal/ e cada bairro, cidade ou estado.

Uso (dentro da pasta do site):   python3 aplicar_imagem_google.py
Pode rodar quantas vezes quiser: não duplica nada. Rode sempre que criar uma página nova.
"""
import glob, json, re, sys

SITE = "https://thalitamacedo.com.br"
IMG = {
    "1x1":  (f"{SITE}/img/thalita-1x1.jpg", 1200, 1200),
    "4x3":  (f"{SITE}/img/thalita-4x3.jpg", 1200, 900),
    "16x9": (f"{SITE}/img/thalita-16x9.jpg", 1280, 720),
}
LISTA = [IMG["1x1"][0], IMG["4x3"][0], IMG["16x9"][0]]
LEGENDA = "Psicóloga Thalita Macedo, de blazer branco, sorrindo"
ROBOTS = '<meta name="robots" content="index, follow, max-image-preview:large">'

def patch_jsonld(html):
    rx = re.compile(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', re.S)
    m = rx.search(html)
    if not m:
        return html, False
    data = json.loads(m.group(2))
    for no in data.get("@graph", []):
        t = no.get("@type")
        if t == "WebPage":
            no["primaryImageOfPage"] = {
                "@type": "ImageObject",
                "url": IMG["1x1"][0], "contentUrl": IMG["1x1"][0],
                "width": IMG["1x1"][1], "height": IMG["1x1"][2],
                "caption": LEGENDA,
            }
            no["image"] = LISTA
            no["thumbnailUrl"] = IMG["1x1"][0]
        elif t in ("ProfessionalService", "Person") and "image" in no:
            no["image"] = LISTA
    novo = json.dumps(data, ensure_ascii=False, indent=2)
    return html[:m.start(2)] + novo + html[m.end(2):], True

def patch_head(html):
    # robots: permite miniatura grande
    if 'name="robots"' not in html:
        html = html.replace('<meta name="theme-color"', ROBOTS + '\n  <meta name="theme-color"', 1)
    # fotos extras para o Google (o og:image 1200x630 continua sendo o primeiro, para redes sociais)
    if "thalita-1x1.jpg" not in html.split("</head>")[0].split("application/ld+json")[0]:
        extra = "".join(
            f'\n  <meta property="og:image" content="{u}">\n  <meta property="og:image:width" content="{w}">\n  <meta property="og:image:height" content="{h}">'
            for k in ("1x1", "4x3") for (u, w, h) in [IMG[k]]
        )
        html = re.sub(r'(<meta property="og:image:alt"[^>]*>)', r'\1' + extra.replace("\\", "\\\\"), html, count=1)
    return html

def main():
    paginas = sorted(set(glob.glob("index.html") + glob.glob("**/index.html", recursive=True)))
    for p in paginas:
        h = open(p, encoding="utf-8").read()
        h, ok = patch_jsonld(h)
        h = patch_head(h)
        open(p, "w", encoding="utf-8").write(h)
        print(("ok   " if ok else "SEM JSON-LD  ") + p)
    # sitemap: troca a imagem de cada URL pela versão quadrada e avisa sobre páginas fora do sitemap
    s = open("sitemap.xml", encoding="utf-8").read()
    s = re.sub(r"<image:loc>[^<]*</image:loc>", f"<image:loc>{IMG['1x1'][0]}</image:loc>", s)
    open("sitemap.xml", "w", encoding="utf-8").write(s)
    for p in paginas:
        url = SITE + "/" + p.replace("index.html", "")
        if url not in s:
            print("AVISO: fora do sitemap ->", url)

main()
