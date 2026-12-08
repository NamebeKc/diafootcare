"""Generate static blog pages and the production sitemap. Run from repository root."""

from datetime import date
from html import escape as h
import json
from pathlib import Path
from subprocess import run
from xml.sax.saxutils import escape as xml

DOMAIN = "https://diafootcare.com"
SOURCES = {
    "nice": ("NICE • Diabetic foot problems recommendations", "https://www.nice.org.uk/guidance/ng19/chapter/recommendations"),
    "nice-public": ("NICE • Diabetic foot care you should expect", "https://www.nice.org.uk/guidance/ng19/ifp/chapter/Diabetic-foot-problems-the-care-you-should-expect"),
    "daily": ("Diabetes UK • How to look after your feet", "https://www.diabetes.org.uk/about-diabetes/looking-after-diabetes/complications/feet/taking-care-of-your-feet"),
    "feet": ("Diabetes UK • Diabetes and feet", "https://www.diabetes.org.uk/about-diabetes/looking-after-diabetes/complications/feet"),
    "neuropathy": ("NHS • Peripheral neuropathy", "https://www.nhs.uk/conditions/peripheral-neuropathy/"),
    "diabetes-neuropathy": ("Diabetes UK • Diabetic neuropathy", "https://www.diabetes.org.uk/about-diabetes/looking-after-diabetes/complications/nerves-neuropathy"),
    "ingrown": ("NHS • Ingrown toenail", "https://www.nhs.uk/conditions/ingrown-toenail/"),
    "fungal": ("NHS • Fungal nail infection", "https://www.nhs.uk/conditions/fungal-nail-infection/"),
    "corns": ("NHS • Corns and calluses", "https://www.nhs.uk/conditions/corns-and-calluses/"),
    "plantar": ("NHS • Plantar fasciitis", "https://www.nhs.uk/conditions/plantar-fasciitis/"),
    "heel": ("NHS • Heel pain", "https://www.nhs.uk/conditions/heel-pain/"),
    "register": ("HCPC • Check the register", "https://www.hcpc-uk.org/check-the-register/"),
}


def read_articles():
    articles = {}
    for block in Path("editorial/articles.txt").read_text().strip().split("\n@"):
        header, body = block.lstrip("@").split("\n", 1)
        slug, keyword, title, summary, category, related, sources = header.split("|")
        *sections, faq = body.strip().split("\n\n")
        question, answer = faq.removeprefix("?").split("|", 1)
        articles[slug] = {
            "keyword": keyword, "title": title, "summary": summary, "category": category,
            "related": related.split(","), "sources": sources.split(","),
            "sections": [section.split("\n", 1) for section in sections],
            "question": question, "answer": answer,
        }
    return articles


def markup(title, summary, route, body, schema):
    url = DOMAIN + route
    structured = json.dumps(schema, ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)} | DiaFootCare</title>
<meta name="description" content="{h(summary)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/assets/logo.png">
<link rel="stylesheet" href="/styles.css?v=5">
<meta property="og:type" content="{'article' if schema['@type'] == 'BlogPosting' else 'website'}">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(summary)}">
<meta property="og:url" content="{url}">
<script type="application/ld+json">{structured}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="head"><div class="wrap nav blog-nav">
<a href="/" class="brand"><img src="/assets/brand.png" alt=""><span>Dia<span>Foot</span>Care</span></a>
<nav aria-label="Main navigation"><a href="/#services">Services</a><a href="/blog/">Foot care blog</a></nav>
<a class="button primary" href="/#appointment">Book a visit</a>
</div></header>
<main id="main">{body}</main>
<footer><div class="wrap foot"><a href="/">DiaFootCare</a><a href="mailto:info@diafootcare.com">info@diafootcare.com</a><small>© DiaFootCare</small></div></footer>
</body>
</html>
"""


def article_page(slug, article, articles):
    route = f"/blog/{slug}/"
    title, summary = article["title"], article["summary"]
    sections = "".join(f"<section><h2>{h(heading)}</h2><p>{h(copy)}</p></section>" for heading, copy in article["sections"])
    sources = "".join(f'<li><a href="{SOURCES[key][1]}">{h(SOURCES[key][0])}</a></li>' for key in article["sources"])
    citations = [SOURCES[key][1] for key in article["sources"]]
    related = "".join(f'<li><a href="/blog/{key}/">{h(articles[key]["title"])}</a></li>' for key in article["related"])
    body = f"""
<article class="guide wrap">
<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/blog/">Foot care blog</a></nav>
<header><p class="eyebrow">{h(article['category'])}</p><h1>{h(title)}</h1>
<p class="intro">{h(summary)}</p><p class="guide-byline">DiaFootCare</p></header>
{sections}
<section><h2>{h(article['question'])}</h2><p>{h(article['answer'])}</p></section>
<section class="guide-links"><h2>Sources</h2><ul>{sources}</ul></section>
<section class="guide-links"><h2>Related guides</h2><ul>{related}</ul></section>
<aside class="panel guide-help"><h2>Need help with routine foot care?</h2>
<p>Explore Medway home visits, virtual consultations and fees.</p>
<div class="actions"><a class="button primary" href="/#appointment">See appointment options</a><a class="button outline" href="/#prices">View fees</a></div></aside>
</article>"""
    schema = {
        "@context": "https://schema.org", "@type": "BlogPosting", "headline": title,
        "description": summary, "inLanguage": "en-GB", "url": DOMAIN + route,
        "mainEntityOfPage": DOMAIN + route, "citation": citations,
        "author": {"@type": "Organization", "name": "DiaFootCare", "url": DOMAIN},
        "publisher": {"@type": "Organization", "name": "DiaFootCare", "url": DOMAIN},
    }
    path = Path(f"blog/{slug}")
    path.mkdir(parents=True, exist_ok=True)
    (path / "index.html").write_text(markup(title, summary, route, body, schema))


def index_page(articles):
    blocks = []
    for category in dict.fromkeys(article["category"] for article in articles.values()):
        cards = [
            f'<article class="panel"><h3><a href="/blog/{slug}/">{h(article["title"])}</a></h3><p>{h(article["summary"])}</p></article>'
            for slug, article in articles.items() if article["category"] == category
        ]
        blocks.append(f'<section><h2>{h(category)}</h2><div class="blog-grid">{"".join(cards)}</div></section>')
    title = "Foot care blog"
    summary = "Practical guides on diabetic foot checks, nail and skin care, heel pain and podiatry home visits in Medway."
    url = DOMAIN + "/blog/"
    body = f"""
<section class="blog-hero"><div class="wrap">
<p class="eyebrow">DIAFOOTCARE</p><h1>{title}</h1><p class="intro">{summary}</p>
</div></section>
<div class="wrap blog-list">
<aside class="urgent"><strong>Urgent diabetic foot symptoms</strong>
<p>For a new wound, signs of infection or a hot, swollen foot, contact your diabetic foot team, GP or NHS 111 urgently. Call 999 if severely unwell.</p></aside>
{''.join(blocks)}
</div>"""
    schema = {"@context": "https://schema.org", "@type": "Blog", "name": title, "url": url, "description": summary}
    Path("blog/index.html").write_text(markup(title, summary, "/blog/", body, schema))


def sitemap_entry(route):
    page = Path(route.strip("/")) / "index.html"
    changes = run(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", str(page)],
        check=True, capture_output=True, text=True,
    ).stdout
    if changes:
        modified = date.today().isoformat()
    else:
        modified = run(
            ["git", "log", "-1", "--format=%cs", "--", str(page)],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
    lastmod = f"<lastmod>{modified}</lastmod>" if modified else ""
    return f"  <url><loc>{xml(DOMAIN + route)}</loc>{lastmod}</url>"


def main():
    articles = read_articles()
    for slug, article in articles.items():
        article_page(slug, article, articles)
    index_page(articles)
    routes = ["/", "/about/", "/contact/", "/terms/", "/blog/"]
    routes.extend(f"/blog/{slug}/" for slug in articles)
    urls = "\n".join(sitemap_entry(route) for route in routes)
    Path("sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')


if __name__ == "__main__":
    main()
