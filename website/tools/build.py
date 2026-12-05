#!/usr/bin/env python3
"""Build javierrodriguezvazquez.es as plain static files for GitHub Pages.

    python3 tools/build.py

Reads data/publications.json and writes, at the repository root:
  index.html                       homepage
  publication/index.html           full catalogue (works without JS)
  publication/<slug>/index.html    one page per publication (URLs kept)
  publication/<slug>/cite.bib      BibTeX
  project/mbzirc/index.html        project page (template for future projects)
  assets/img/hero-illustration*.svg  exportable hero artwork
  404.html, sitemap.xml, robots.txt, CNAME, .nojekyll

Images: drop files into assets/img/ with the names in IMAGES below and they
replace the linked placeholders on the next build.
"""
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from hero import hero_svg, legend_html  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "javierrodriguezvazquez.es"
SITE = f"https://{DOMAIN}"
ME = "Javier Rodríguez Vázquez"
YEAR_NOW = 2026

LINKEDIN = "https://www.linkedin.com/in/francisco-javier-rodriguez-vazquez-b1a764124"
SCHOLAR = "https://scholar.google.es/citations?hl=en&user=t1l1vIQAAAAJ"
ORCID = "https://orcid.org/0000-0003-0305-7806"

# image files looked up in assets/img/ (placeholders are used until they exist)
IMAGES = {
    "portrait": "portrait.jpg",
    "plants": "remotesensing-15-01700-g001.jpg",
    "mbzirc": "mbzirc.jpg",
}

TYPE_LABEL = {"article": "Journal article", "inproceedings": "Conference paper", "phdthesis": "Thesis"}
TYPE_FILTER = {"article": "journal", "inproceedings": "conference", "phdthesis": "thesis"}

e = lambda s: html.escape(str(s), quote=True)  # noqa: E731


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def img_exists(key):
    return (ROOT / "assets" / "img" / IMAGES[key]).exists()


# ------------------------------------------------------------------ layout

GLYPH_PATHS = {
    "research": ("M3 16 L17 11 L31 6", [(3, 16), (17, 11), (31, 6)]),
    "work": ("M3 6 L17 19 L31 16", [(3, 6), (17, 19), (31, 16)]),
    "experience": ("M3 6 L17 3 L31 6", [(3, 6), (17, 3), (31, 6)]),
    "contact": ("M3 16 L17 19 L31 16", [(3, 16), (17, 19), (31, 16)]),
}
NODES = [(3, 6), (3, 16), (17, 3), (17, 11), (17, 19), (31, 6), (31, 16)]
EDGES = ("M3 6 L17 3 M3 6 L17 11 M3 6 L17 19 M3 16 L17 3 M3 16 L17 11 M3 16 L17 19 "
         "M17 3 L31 6 M17 3 L31 16 M17 11 L31 6 M17 11 L31 16 M17 19 L31 6 M17 19 L31 16")


def glyph(kind):
    lit, on = GLYPH_PATHS[kind]
    circles = "".join(
        f'<circle cx="{x}" cy="{y}" r="{2.2 if (x, y) in on else 2}" fill="var({"--teal" if (x, y) in on else "--muted"})"/>'
        for x, y in NODES)
    return (f'<svg width="34" height="22" viewBox="0 0 34 22" aria-hidden="true">'
            f'<path d="{EDGES}" stroke="var(--rule)" stroke-width="1" fill="none"/>'
            f'<path class="lit" d="{lit}" stroke="var(--teal)" stroke-width="1.4" fill="none"/>{circles}</svg>')


def sec_label(kind, text):
    return f'<p class="sec-label label">{glyph(kind)}<span>{e(text)}</span></p>'


NAV = [("Research", "/#research", "01"), ("Selected Work", "/#work", "02"),
       ("Publications", "/publication/", "/publication/"), ("Experience", "/#experience", "03")]


def page(title, description, path, body, current=None, metadata=""):
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=" + chr(34) + "page" + chr(34) if label == current else ""}>'
        f'{label} <span class="nav-num" aria-hidden="true">{num}</span></a></li>'
        for label, href, num in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
{metadata}
<meta name="theme-color" content="#161512">
<script>try{{if(localStorage.getItem('theme')==='light')document.documentElement.setAttribute('data-theme','light')}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Instrument+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<script src="/assets/js/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap">
<a class="brand" href="/">{ME}</a>
<div class="header-right">
<nav id="site-nav" class="site-nav" aria-label="Main"><ul>{nav}<li class="theme-li"><button type="button" class="pill-btn" data-theme-toggle hidden>Light</button></li></ul></nav>
<button type="button" class="menu-btn" aria-expanded="false" aria-controls="site-nav">
<svg class="i-open" viewBox="0 0 14 14" aria-hidden="true"><path d="M1 4 H13 M1 10 H13" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
<svg class="i-close" viewBox="0 0 14 14" aria-hidden="true"><path d="M2 2 L12 12 M12 2 L2 12" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
Menu</button>
</div>
</div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<div class="wrap"><span>© {YEAR_NOW} {ME}</span><span>{DOMAIN}{e(path)}</span></div>
</footer>
</body>
</html>
"""


def figure(key, ratio, href, ph_label, ph_link, caption, credit, alt):
    if img_exists(key):
        media = f'<a class="fig-media {ratio}" href="{e(href)}"><img src="/assets/img/{IMAGES[key]}" alt="{e(alt)}" loading="lazy"></a>'
    else:
        media = (f'<!-- TODO: add assets/img/{IMAGES[key]} (alt: {e(alt)}) -->'
                 f'<a class="fig-media {ratio}" href="{e(href)}"><span class="ph-label">{e(ph_label)}</span>'
                 f'<span class="ph-link">{e(ph_link)} ↗</span></a>')
    return (f'<figure class="fig">{media}<figcaption>{caption} '
            f'<span class="credit">{credit}</span></figcaption></figure>')


# ------------------------------------------------------------------ publications

def author_html(authors):
    return ", ".join(f"<strong>{e(a)}</strong>" if a == ME else e(a) for a in authors)


def venue_text(p):
    v = p["venue"]
    if p["type"] == "phdthesis":
        return f"Doctoral thesis, {v}"
    s = v
    if p.get("volume"):
        s += f", {p['volume']}"
        if p.get("number"):
            s += f"({p['number']})"
    if p.get("pages"):
        s += f", {p['pages']}"
    return s


def pub_links(p, with_cite=True):
    L = p.get("links", {})
    out = []
    if L.get("pdf"): out.append(("PDF", L["pdf"]))
    if p.get("doi"): out.append(("DOI", f"https://doi.org/{p['doi']}"))
    if L.get("video"): out.append(("Video", L["video"]))
    if L.get("code"): out.append(("Code", L["code"]))
    if L.get("project"): out.append(("Project", L["project"]))
    if L.get("source"): out.append(("Source", L["source"]))
    if L.get("preprint"): out.append(("Preprint", L["preprint"]))
    if L.get("supplement"): out.append(("Supplement", L["supplement"]))
    if with_cite: out.append(("Cite", f"/publication/{p['slug']}/cite.bib"))
    return out


def bibtex(p):
    kind = p["type"]
    first = p["authors"][0].split()[-1]
    fields = [("title", "{" + p["title"] + "}"), ("author", " and ".join(p["authors"])), ("year", str(p["year"]))]
    if kind == "article": fields.append(("journal", p["venue"]))
    elif kind == "inproceedings": fields.append(("booktitle", p["venue"]))
    else: fields.append(("school", p["venue"]))
    for k in ("volume", "number"):
        if p.get(k): fields.append((k, p[k]))
    if p.get("pages"): fields.append(("pages", p["pages"].replace("–", "--")))
    if p.get("doi"): fields.append(("doi", p["doi"]))
    fields.append(("url", f"{SITE}/publication/{p['slug']}/"))
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in fields)
    key = re.sub(r"[^A-Za-z]", "", norm(first)) + str(p["year"]) + "_" + p["slug"].split("_")[0]
    return f"@{kind}{{{key},\n{body}\n}}\n"


def catalogue(pubs):
    years = sorted({p["year"] for p in pubs}, reverse=True)
    groups = []
    for y in years:
        items = []
        for p in [p for p in pubs if p["year"] == y]:
            links = "".join(f'<li><a href="{e(h)}" aria-label="{l}: {e(p["title"])}">{l}</a></li>' for l, h in pub_links(p))
            search = e(norm(p["title"] + " " + " ".join(p["authors"])))
            items.append(
                f'<li class="pub" data-year="{y}" data-type="{TYPE_FILTER[p["type"]]}" data-search="{search}">'
                f'<h3><a href="/publication/{p["slug"]}/">{e(p["title"])}</a></h3>'
                f'<p class="authors">{author_html(p["authors"])}</p>'
                f'<p class="venue"><em>{e(venue_text(p))}</em> · {y} · {TYPE_LABEL[p["type"]]}</p>'
                f'<ul class="links">{links}</ul></li>')
        groups.append(f'<section class="year-group" aria-labelledby="y{y}"><h2 id="y{y}">{y}</h2>'
                      f'<ol class="pub-list">{"".join(items)}</ol></section>')
    year_opts = "".join(f'<option value="{y}">{y}</option>' for y in years)
    body = f"""
<div class="wrap pubs-layout">
<div class="pubs-side">
<p class="label">Catalogue</p>
<h1 class="page-h1">Publications</h1>
<p class="sub">All publications, newest first. Also on <a href="{e(SCHOLAR)}">Google Scholar</a> and <a href="{ORCID}">ORCID</a>.</p>
<form id="pub-filters" class="filters" role="search" aria-label="Filter publications" hidden>
<div class="field"><label for="pub-q">Search title or author</label>
<input id="pub-q" class="input" type="search" placeholder="e.g. domain shift, Campoy" autocomplete="off"></div>
<div class="field"><label for="pub-year">Year</label>
<select id="pub-year" class="input"><option value="all">All years</option>{year_opts}</select></div>
<fieldset><legend>Type</legend><div class="type-pills">
<button type="button" class="type-pill" data-type="all" aria-pressed="true">All</button>
<button type="button" class="type-pill" data-type="journal" aria-pressed="false">Journal</button>
<button type="button" class="type-pill" data-type="conference" aria-pressed="false">Conference</button>
<button type="button" class="type-pill" data-type="thesis" aria-pressed="false">Thesis</button>
</div></fieldset>
</form>
<p id="pub-count" class="count" aria-live="polite">{len(pubs)} publications</p>
</div>
<div>
<div id="pub-empty" class="empty" hidden>
<h2>No publications match these filters.</h2>
<p class="muted">Try a different word, or show the full catalogue.</p>
<button type="button" id="pub-reset" class="reset-btn">Reset filters</button>
</div>
{"".join(groups)}
</div>
</div>"""
    return page("Publications · " + ME, f"Publications by {ME}: robot learning, perception for UAVs, memory for autonomous agents.",
                "/publication/", body, current="Publications")


def pub_page(p):
    links = pub_links(p, with_cite=False)
    btns = "".join(
        f'<a class="btn {"btn-primary" if i == 0 else "btn-ghost"} btn-sm" href="{e(h)}">{l}</a>' for i, (l, h) in enumerate(links))
    bib = bibtex(p)
    body = f"""
<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/publication/">Publications</a> <span aria-hidden="true">/</span> <span aria-current="page">{p['year']}</span></nav>
<article class="pub-detail">
<p class="label">{TYPE_LABEL[p['type']]} · {e(f"{p.get('month', '')} {p['year']}".strip())}</p>
<h1 class="page-h1">{e(p['title'])}</h1>
<p class="authors">{author_html(p['authors'])}</p>
<p class="venue"><em>{e(venue_text(p))}</em></p>
<div class="actions">{btns}</div>
{('<section class="bib"><h2>Abstract</h2><p class="prose" style="margin-top:12px">' + e(p['abstract']) + '</p></section>') if p.get('abstract') else ''}
<section class="bib" aria-labelledby="bib-h">
<h2 id="bib-h">Cite</h2>
<pre id="bib-{p['slug']}">{e(bib)}</pre>
<p style="margin-top:12px;display:flex;gap:16px;flex-wrap:wrap"><a href="cite.bib" download>Download .bib</a>
<button type="button" class="pill-btn" data-copy="bib-{p['slug']}" hidden>Copy BibTeX</button></p>
</section>
</article>
</div>"""
    fields = [("title", p["title"]), ("publication_date", p["date"].replace("-", "/"))]
    fields.extend(("author", author) for author in p["authors"])
    venue_field = {"article": "journal_title", "inproceedings": "conference_title", "phdthesis": "dissertation_institution"}
    fields.append((venue_field[p["type"]], p["venue"]))
    if p.get("doi"):
        fields.append(("doi", p["doi"]))
    metadata = "\n".join(f'<meta name="citation_{name}" content="{e(value)}">' for name, value in fields)
    return page(p["title"], f"{TYPE_LABEL[p['type']]} ({p['year']}): {p['title']}.", f"/publication/{p['slug']}/", body,
                current="Publications", metadata=metadata), bib


# ------------------------------------------------------------------ homepage

def homepage():
    portrait = (f'<img class="portrait" src="/assets/img/{IMAGES["portrait"]}" alt="Portrait of {ME}" width="64" height="64">'
                if img_exists("portrait") else
                f'<!-- TODO: add assets/img/{IMAGES["portrait"]} --><span class="portrait" aria-hidden="true"></span>')
    hero_fig = f"""
<figure class="hero-fig">
{hero_svg("row", "r", "svg-row")}
{hero_svg("stack", "s", "svg-stack")}
<figcaption>Conceptual illustration · UAV inspection</figcaption>
{legend_html()}
<div class="fig-bar">
<div class="fig-controls" hidden>
<button type="button" class="hl-btn" aria-pressed="false"><svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>Highlight what was remembered</button>
</div>
</div>
</figure>"""

    plants = figure("plants", "r-square", "https://www.mdpi.com/2072-4292/15/6/1700",
                    "Figure 1 · Remote Sensing 15(6), 1700", "Open Figure 1 in the paper",
                    "Figure 1. Domain gap between crop domains in a pineapple dataset: lighting, growth stage and soil change from field to field.",
                    'Credit: Rodríguez Vázquez et al., <em>Remote Sensing</em> 15(6), 1700, 2023 · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>',
                    "Nine aerial photographs of pineapple fields showing differences in lighting, plant growth stage and soil colour.")
    mbzirc = figure("mbzirc", "r-3-2", "/assets/img/mbzirc.jpg",
                    "Field photograph · MBZIRC 2020", "Project page",
                    "SkyEye at MBZIRC 2020, Abu Dhabi.", "Source: my original MBZIRC project page",
                    "SkyEye team members posing together at the MBZIRC awards ceremony.")
    body = f"""
<section class="hero" aria-labelledby="hero-name">
<div class="wrap hero-grid">
<div class="hero-copy">
<div class="id rise">{portrait}<div><h1 id="hero-name">{ME}</h1><p>Principal Researcher at ARQUIMEA Research Center</p></div></div>
<p class="headline rise d1">How can a robot use what it has experienced to adapt to new situations and learn new skills?</p>
<p class="intro rise d2">I lead research on Generalizable Autonomy at ARQUIMEA Research Center. I study what embodied agents should remember, when they should retrieve it, and how they can use it to change what they do. My background is in aerial robotics, with a focus on UAV perception.</p>
<div class="actions rise d3">
<a class="btn btn-primary" href="#work">Explore selected work <span class="arrow" aria-hidden="true">→</span></a>
<a class="btn btn-ghost" href="/publication/">View all publications</a>
</div>
</div>
{hero_fig}
</div>
</section>

<section id="research" class="section" aria-labelledby="research-h">
<div class="wrap">
<div class="split">
<div>{sec_label("research", "01 · Current research")}<h2 id="research-h" class="h2">Generalizable Autonomy</h2></div>
<div>
<p class="lead">I want robots to get better at handling unfamiliar situations through their own experience. My research asks how an embodied agent can build a memory it can organise, query and use throughout its operational life.</p>
<p class="sub">My work in deep learning and onboard perception for UAVs showed me how much real-world conditions can vary. At ARQUIMEA Research Center, I lead a team investigating how agents can act on what they learn from that variation.</p>
</div>
</div>
<div class="qgrid">
<article class="q-card"><p class="tag">Q1 · RETAIN</p><h3>What should an agent keep from experience?</h3>
<p>Experience is abundant; memory is not. I look at which observations, outcomes and failures are worth keeping, and how episodes can be grouped into higher-level memories that stay useful as the world and the agent change.</p></article>
<article class="q-card"><p class="tag">Q2 · RETRIEVE</p><h3>When is a past observation relevant?</h3>
<p>Two situations can look alike and need different actions, or look different and share the one cue that matters. I study how an agent decides that something it has lived through bears on what it faces now, and when it does not.</p></article>
<article class="q-card"><p class="tag">Q3 · ACT</p><h3>Reuse a skill, adapt it, or try a new one?</h3>
<p>I explore how world models and planning could help an agent evaluate its options, and how robot learning could turn a successful new strategy into a reusable skill.</p></article>
</div>
</div>
</section>

<section id="work" class="section" aria-labelledby="work-h">
<div class="wrap">
{sec_label("work", "02 · Selected work")}
<h2 id="work-h" class="h2">Selected work</h2>

<article class="work-row">
{plants}
<div>
<p class="meta">Doctoral thesis · Universidad Politécnica de Madrid · 2024</p>
<h3><a href="/publication/phd_thesis24/">Adaptive learning for robotic perception</a></h3>
<dl class="facts">
<dt>Problem</dt><dd>Changes in light, crop stage and soil can make a model trained in one field less reliable in another. Annotating every new field is costly.</dd>
<dt>My work</dt><dd>My doctoral research cut the labels a detector needs, using dot supervision instead of boxes, and adapted models to new domains without new labels. In <a href="/publication/domainadaptation_remotesensing23/">Overcoming Domain Shift in Neural Networks for Accurate Plant Counting in Aerial Images</a>, I developed the methodology and contributed to the software and analysis.</dd>
<dt>Consult</dt><dd class="link-row"><a href="/publication/phd_thesis24/">Thesis page</a><a href="https://oa.upm.es/81506/">Full thesis (UPM)</a><a href="/publication/domainadaptation_remotesensing23/">Paper, Remote Sensing 2023</a></dd>
</dl>
<!-- TODO: add a Code link once github.com/cvar-upm/tropical_plant_counting_UDA releases the code -->
</div>
</article>

<article class="work-row">
{mbzirc}
<div>
<p class="meta">SkyEye team · MBZIRC · 2020 · UAV / UGV</p>
<h3><a href="/project/mbzirc/">UAV perception for MBZIRC</a></h3>
<dl class="facts">
<dt>Problem</dt><dd>An autonomous aerial robot needs dependable onboard vision despite limited computing power, rapid motion and changing outdoor light.</dd>
<dt>My work</dt><dd>I led the perception work and developed onboard perception modules for an NVIDIA Jetson AGX Xavier. The SkyEye team placed 3rd in the Grand Challenge.</dd>
<dt>Consult</dt><dd class="link-row"><a href="/project/mbzirc/">Project page</a><a href="https://vimeo.com/399405150">Video</a><a href="/publication/mbzirc_fieldrobotics20/">Field Robotics, 2022</a><a href="/publication/skyeye_mbzirc20/">SkyEye team report, 2020</a></dd>
</dl>
</div>
</article>

<article class="work-row">
<div class="work-evidence">
<p class="meta">Sensors · 2024</p>
<p><a href="https://www.mdpi.com/1424-8220/24/3/777">See the paper and field-trial figures</a></p>
</div>
<div>
<p class="meta">CVAR–UPM · UAV inspection</p>
<h3><a href="/publication/realtime_sensors23/">Onboard perception for solar farm inspection</a></h3>
<dl class="facts">
<dt>Problem</dt><dd>An inspection UAV needs to locate solar panels in real time from images captured in flight.</dd>
<dt>My work</dt><dd>I designed the methodology for keypoint-based panel detection, contributed to the software, and analysed the results. Our team evaluated the method in real inspection flights.</dd>
<dt>Consult</dt><dd class="link-row"><a href="/publication/realtime_sensors23/">Publication and citation</a><a href="https://www.mdpi.com/1424-8220/24/3/777">Open-access paper</a></dd>
</dl>
</div>
</article>

<article class="work-row">
<div class="work-evidence">
<p class="meta">Computers &amp; Graphics · 2025</p>
<p><a href="https://www.mslab.es/projects/Delighting/contents/paper.pdf#page=2">See Figure 1 in the paper</a></p>
<p class="muted">From one flatbed scan to estimated material properties and a rendered fabric.</p>
</div>
<div>
<p class="meta">SEDDI · 2023–2024 · related publication 2025</p>
<h3><a href="/publication/flatbed_scanner25/">Visual material understanding</a></h3>
<dl class="facts">
<dt>Problem</dt><dd>How a fabric reflects and transmits light usually takes a dedicated capture rig to measure. Can a single scan from an ordinary flatbed scanner be enough?</dd>
<dt>My work</dt><dd>At SEDDI I worked on learning-based fabric digitisation and generative material modelling. I later co-authored the <a href="/publication/flatbed_scanner25/">2025 scanner paper</a> with ARQUIMEA Research Center as my published affiliation.</dd>
<!-- TODO: confirm my specific contribution to the scanner paper -->
<dt>Consult</dt><dd class="link-row"><a href="/publication/flatbed_scanner25/">Publication</a><a href="https://www.mslab.es/projects/Delighting/">Paper and supplementary materials</a></dd>
</dl>
</div>
</article>

<p class="all-link"><a href="/publication/">View all publications <span class="arrow" aria-hidden="true">→</span></a></p>
</div>
</section>

<section id="experience" class="section" aria-labelledby="exp-h">
<div class="wrap split">
<div>
{sec_label("experience", "03 · Experience")}
<h2 id="exp-h" class="h2">Experience</h2>
<p class="sub">PhD in Artificial Intelligence, Universidad Politécnica de Madrid, 2024.</p>
</div>
<ol class="exp-list">
<li class="exp"><p class="when">2024 — present</p><div>
<h3>ARQUIMEA Research Center</h3>
<ol class="steps">
<li class="now"><strong>Principal Researcher</strong> · Generalizable Autonomy <span class="date">· Jan 2026</span></li>
<li>Project Leader <span class="date">· Jun 2025</span></li>
<li>Postdoctoral Researcher <span class="date">· May 2024</span></li>
</ol>
<p class="desc">I lead the Generalizable Autonomy research line and its team.</p>
</div></li>
<li class="exp"><p class="when">2023 — 2024</p><div><h3>SEDDI</h3><p class="role">Research Scientist</p>
<p class="desc">I worked on learning-based fabric digitisation and generative material modelling.</p></div></li>
<li class="exp"><p class="when">2017 — 2023</p><div><h3>Computer Vision and Aerial Robotics Group, UPM</h3><p class="role">Research Scientist</p>
<p class="desc">I developed deep-learning methods for onboard UAV perception, including real-time detection for infrastructure inspection and perception for SkyEye at MBZIRC 2020.</p></div></li>
<li class="exp"><p class="when">2014 — 2020</p><div><h3 style="font-size:18px">Earlier roles</h3>
<p class="desc">Research Assistant, GFMC (UPM) · Research Assistant, Universidad de Cádiz · Consulting Intern, Altran</p></div></li>
</ol>
</div>
</section>

<section id="contact" class="section" aria-labelledby="contact-h">
<div class="wrap split">
<div>{sec_label("contact", "04 · Contact")}</div>
<div>
<h2 id="contact-h" class="contact-h">If you work on embodied agents, robot memory or perception in the field and see a collaboration, I would like to hear from you.</h2>
<ul class="contact-links">
<li><a href="{LINKEDIN}">LinkedIn</a></li>
<li><a href="{e(SCHOLAR)}">Google Scholar</a></li>
<li><a href="{ORCID}">ORCID</a></li>
</ul>
</div>
</div>
</section>"""
    return page(f"{ME} · Principal Researcher, ARQUIMEA Research Center",
                "How can a robot use what it has experienced to adapt to new situations and learn new skills? "
                "Research on Generalizable Autonomy and lifelong memory for embodied agents.",
                "/", body)


# ------------------------------------------------------------------ project

def project_mbzirc():
    photo = figure("mbzirc", "r-3-2", "/assets/img/mbzirc.jpg",
                   "Field photograph · MBZIRC 2020", "Open the full photograph",
                   "SkyEye at MBZIRC 2020, Abu Dhabi.", "Source: my original MBZIRC project page",
                   "SkyEye team members posing together at the MBZIRC awards ceremony.")
    body = f"""
<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/#work">Selected work</a> <span aria-hidden="true">/</span> <span aria-current="page">MBZIRC 2020</span></nav>
<div class="project-top">
{photo}
<div>
<p class="label">Project · 2020</p>
<h1 class="page-h1">UAV perception for MBZIRC 2020</h1>
<p class="intro" style="margin-top:18px">Making visual perception work onboard an autonomous aerial robot, under field conditions, for the SkyEye team at the Mohamed Bin Zayed International Robotics Challenge.</p>
<dl class="context">
<dt>Context</dt><dd>MBZIRC 2020, Abu Dhabi, UAE</dd>
<dt>Team</dt><dd>SkyEye</dd>
<dt>My role</dt><dd>Perception lead</dd>
<dt>Platform</dt><dd>NVIDIA Jetson AGX Xavier, onboard</dd>
</dl>
<div class="actions" style="margin-top:28px">
<a class="btn btn-primary btn-sm" href="https://vimeo.com/399405150"><svg width="10" height="12" viewBox="0 0 10 12" aria-hidden="true"><path d="M0 0 L10 6 L0 12 z" fill="currentColor"/></svg>Watch video</a>
<a class="btn btn-ghost btn-sm" href="/publication/mbzirc_fieldrobotics20/">Field Robotics paper</a>
<a class="btn btn-ghost btn-sm" href="/publication/skyeye_mbzirc20/">Team report</a>
</div>
</div>
</div>
</div>

<section class="section" aria-labelledby="problem-h"><div class="wrap prose-row">
<h2 id="problem-h">The problem</h2>
<div class="prose"><p>A detector that scores well offline is only the start. On an autonomous aerial robot, every frame has to be processed onboard, in real time, on embedded hardware, while the vehicle moves fast through an outdoor arena. Light changes, targets move, and a competition trial gives no chance to retune.</p>
<p class="muted">The robot needed timely detections it could use to make decisions during flight.</p></div>
<div></div></div></section>

<section class="section" aria-labelledby="contrib-h"><div class="wrap prose-row">
<h2 id="contrib-h">My contribution</h2>
<div class="prose"><p class="big">I led the perception work and developed onboard perception modules for an NVIDIA Jetson AGX Xavier.</p>
<p class="muted">The work took a year of hardware and software development before the challenge, inside the team at UPM’s Computer Vision and Aerial Robotics Group.</p></div>
<div></div></div></section>

<section class="section" aria-labelledby="team-h"><div class="wrap prose-row">
<h2 id="team-h">What the team demonstrated</h2>
<div class="prose"><p>SkyEye placed <strong>3rd in the Grand Challenge</strong> at MBZIRC 2020, in a field of more than 25 university teams.</p>
<p class="muted">The Field Robotics article documents the team’s autonomous aerial robot for high-speed search and intercept. The team report describes the hardware and software SkyEye developed for the challenge’s aerial and ground-robot tasks.</p></div>
<div></div></div></section>

<section id="explore" class="section" aria-labelledby="explore-h"><div class="wrap">
<h2 id="explore-h" style="font-size:24px">Explore the work</h2>
<div class="cards">
<article class="card"><p class="label">Video · Vimeo</p>
<h3><a href="https://vimeo.com/399405150">SkyEye team introduction</a></h3>
<p class="small">Public video from UPM's Computer Vision and Aerial Robotics Group.</p></article>
<article class="card"><p class="label">Journal article · 2022</p>
<h3><a href="/publication/mbzirc_fieldrobotics20/">Autonomous Aerial Robot for High-Speed Search and Intercept Applications</a></h3>
<p class="small">Rodríguez-Ramos, A., Alvarez-Fernandez, A., Bavle, H., Rodríguez Vázquez, J., et al. <em>Field Robotics</em>, 2(1), 1320–1350.</p>
<p class="links"><a href="https://arxiv.org/pdf/2112.05465.pdf">PDF</a><a href="https://doi.org/10.55417/fr.2022044">DOI</a><a href="/publication/mbzirc_fieldrobotics20/cite.bib">Cite</a></p></article>
<article class="card"><p class="label">Team report · 2020</p>
<h3><a href="/publication/skyeye_mbzirc20/">The SkyEye Team Participation in the 2020 Mohamed Bin Zayed International Robotics Challenge</a></h3>
<p class="small">Suárez Fernández, R. A., Rodríguez-Ramos, A., et al. <em>MBZIRC Symposium</em>, Abu Dhabi.</p>
<p class="links"><a href="https://vimeo.com/399137661">Video</a><a href="/publication/skyeye_mbzirc20/cite.bib">Cite</a></p></article>
</div>
<p style="margin-top:36px"><a href="/#work">← Back to selected work</a></p>
</div></section>"""
    return page("UAV perception for MBZIRC 2020 · " + ME,
                "Onboard perception for the SkyEye team's autonomous aerial robot at MBZIRC 2020.",
                "/project/mbzirc/", body, current="Selected Work")


def not_found():
    body = """<div class="wrap" style="padding:96px 0 120px;max-width:720px">
<p class="label">404</p><h1 class="page-h1">This page is not here.</h1>
<p class="sub">It may have moved. Try the <a href="/">homepage</a> or the <a href="/publication/">publication catalogue</a>.</p></div>"""
    return page("Not found · " + ME, "Page not found.", "/404.html", body)


# ------------------------------------------------------------------ standalone hero asset

def standalone_svg(layout):
    css = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")
    h_rules = "\n".join(l for l in css.splitlines() if l.startswith(".h-") or l.startswith(".cue"))
    svg = hero_svg(layout, "a")
    style = (f"<style>svg{{--bg:#161512;--surface:#1E1D19;--surface-2:#2A2823;--rule:#3A3730;--text:#ECE7DC;"
             f"--muted:#ABA597;--teal:#5CC2B5;--rust:#DE8F63;--sans:'Instrument Sans',sans-serif;"
             f"--mono:'IBM Plex Mono',monospace;background:var(--bg)}}"
             f"@media (prefers-color-scheme:light){{svg{{--bg:#F6F2EA;--surface:#EEE9DE;--surface-2:#E2DCCD;"
             f"--rule:#D2CBBB;--text:#23221F;--muted:#5D594F;--teal:#0E6B64;--rust:#A24E2B}}}}\n{h_rules}</style>")
    return svg.replace("</defs>", "</defs>" + style, 1)


# ------------------------------------------------------------------ main

def write(rel, text):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    pubs = json.loads((ROOT / "data/publications.json").read_text(encoding="utf-8"))
    pubs.sort(key=lambda p: p["date"], reverse=True)
    write("index.html", homepage())
    write("publication/index.html", catalogue(pubs))
    for p in pubs:
        html_text, bib = pub_page(p)
        write(f"publication/{p['slug']}/index.html", html_text)
        write(f"publication/{p['slug']}/cite.bib", bib)
    write("project/mbzirc/index.html", project_mbzirc())
    write("404.html", not_found())
    write("assets/img/hero-illustration.svg", standalone_svg("row"))
    write("assets/img/hero-illustration-stacked.svg", standalone_svg("stack"))
    write("assets/img/favicon.svg",
          '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#161512"/>'
          '<path d="M6 10 L16 16 L26 10 M6 22 L16 16 L26 22" stroke="#3A3730" stroke-width="1.5" fill="none"/>'
          '<path d="M6 22 L16 16 L26 10" stroke="#5CC2B5" stroke-width="2" fill="none"/>'
          '<circle cx="6" cy="10" r="2.6" fill="#ABA597"/><circle cx="6" cy="22" r="2.8" fill="#5CC2B5"/>'
          '<circle cx="16" cy="16" r="2.8" fill="#5CC2B5"/><circle cx="26" cy="10" r="2.8" fill="#5CC2B5"/>'
          '<circle cx="26" cy="22" r="2.6" fill="#ABA597"/></svg>')
    urls = ["/", "/publication/", "/project/mbzirc/"] + [f"/publication/{p['slug']}/" for p in pubs]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    write("CNAME", DOMAIN + "\n")
    write(".nojekyll", "")
    print(f"built {len(urls)} pages · {len(pubs)} publications")


if __name__ == "__main__":
    main()
