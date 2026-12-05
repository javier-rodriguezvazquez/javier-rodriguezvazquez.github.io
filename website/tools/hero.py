"""Original hero illustration: 'Conceptual illustration · UAV inspection'.

One source, two layouts:
  row   viewBox 0 0 760 445  (T1 | T2 side by side over a full-width memory strip)
  stack viewBox 0 0 360 700  (T1, T2, memory strip stacked)

Colours come from CSS classes (see .h-* in assets/css/site.css).
"""


def _drone(x, y):
    return (
        f'<g class="h-drone" transform="translate({x},{y})">'
        '<line class="h-d-arm" x1="-22" y1="-1" x2="22" y2="-1"/>'
        '<ellipse class="h-d-part" cx="-22" cy="-5" rx="12" ry="2.4"/>'
        '<ellipse class="h-d-part" cx="22" cy="-5" rx="12" ry="2.4"/>'
        '<rect class="h-d-part" x="-9" y="-5" width="18" height="9" rx="3" style="stroke-width:1.4"/>'
        '<circle class="h-d-cam" cx="0" cy="8" r="2.6"/>'
        '<path class="h-d-part" d="M-8 4 L-11 9 M8 4 L11 9" style="fill:none"/>'
        '</g>'
    )


def _small_drone(x, y, cls="", opacity=1.0):
    return (
        f'<g class="h-drone {cls}" transform="translate({x},{y})" opacity="{opacity}">'
        '<line class="h-d-arm" x1="-18" y1="0" x2="18" y2="0" style="stroke-width:1.4"/>'
        '<ellipse class="h-d-part" cx="-18" cy="-3" rx="9" ry="2"/>'
        '<ellipse class="h-d-part" cx="18" cy="-3" rx="9" ry="2"/>'
        '<rect class="h-d-part" x="-7" y="-4" width="14" height="8" rx="2.5"/>'
        '</g>'
    )


def _scene(uid, title, glare_label):
    return (
        '<rect class="h-frame" x="0.5" y="0.5" width="359" height="249" rx="6"/>'
        f'<text class="h-title" x="16" y="25">{title}</text>'
        '<g class="ctx">'
        '<line class="h-rule" x1="16" y1="220" x2="344" y2="220"/>'
        '<circle class="h-sun" cx="40" cy="56" r="9"/>'
        '<path class="h-rays" d="M40 41 V37 M40 71 V75 M25 56 H21 M55 56 H59 M29 45 L26 42 M51 67 L54 70 M51 45 L54 42 M29 67 L26 70"/>'
        '<polygon class="h-beam" points="48,62 214,170 238,176"/>'
        '<polygon class="h-panel" points="96,200 276,200 300,164 120,164"/>'
        '<path class="h-rule" d="M141 200 L165 164 M186 200 L210 164 M231 200 L255 164 M108 182 L288 182"/>'
        '<path class="h-legs" d="M130 200 V220 M262 200 V220"/>'
        f'<ellipse class="h-glare" cx="226" cy="173" rx="22" ry="10" fill="url(#hatch-{uid})"/>'
        f'<text class="h-rust-text" x="196" y="214" text-anchor="middle">{glare_label}</text>'
        '<line class="h-rust-line" x1="208" y1="205" x2="220" y2="183" style="stroke-width:.8"/>'
        '{EXTRA_CTX}'
        '<polygon class="h-view" points="170,68 200,180 254,166"/>'
        + _drone(170, 58) +
        '</g>'
    )


def _panel1(uid):
    s = _scene(uid, "T1 · FIRST INSPECTION", "GLARE").replace("{EXTRA_CTX}", "")
    return (
        '<g>' + s
        + _small_drone(318, 116, "teal", 0.75)
        + '<polygon class="h-teal-area cue" points="308,122 232,170 252,180"/>'
        '<polygon class="h-teal-area cue" points="198,182 243,182 255,164 210,164" style="fill-opacity:.18"/>'
        '<path class="h-teal" d="M216 170 l5 3 l-3 3 l6 3" style="stroke-width:1.4"/>'
        '<path class="h-teal" d="M224 183 L220 250" stroke-dasharray="2 3" style="stroke-width:1.2"/>'
        '<text class="h-teal-text" x="348" y="230" text-anchor="end">A side view</text>'
        '<text class="h-teal-text" x="348" y="244" text-anchor="end">revealed the target.</text>'
        '</g>'
    )


def _panel2(uid, transform):
    extra = (
        '<path class="h-rust-line" d="M284 172 V220" style="stroke-width:2"/>'
        f'<circle class="h-glare" cx="284" cy="150" r="22" fill="url(#hatch-{uid})" style="stroke-width:1.4"/>'
        '<text class="h-rust-text" x="348" y="84" text-anchor="end" style="font-size:9px">EARLIER SIDE VIEW</text>'
        '<text class="h-rust-text" x="348" y="96" text-anchor="end" style="font-size:9px">PARTLY OBSTRUCTED</text>'
        + _small_drone(318, 116, "teal dashed", 0.4) +
        '<path class="h-teal" d="M308 122 L292 132" stroke-dasharray="1 3" style="stroke-width:1.2"/>'
        '<path class="h-rust-line" d="M290 126 l7 7 M297 126 l-7 7" style="stroke-width:1.8;stroke-linecap:round"/>'
    )
    s = _scene(uid, "T2 · LATER INSPECTION", "GLARE RETURNS").replace("{EXTRA_CTX}", extra)
    return (
        f'<g transform="{transform}">' + s
        + _small_drone(70, 112, "teal dashed")
        + '<polygon class="h-teal-area" points="80,118 206,172 224,182" stroke-dasharray="5 4" style="fill-opacity:.08;stroke-width:1.4"/>'
        '<polygon class="h-teal" points="198,182 243,182 255,164 210,164" stroke-dasharray="3 3" style="stroke-width:1.6"/>'
        '<text class="h-teal-text" x="14" y="94">Try a new angle.</text>'
        '<rect class="h-chip" x="16" y="186" width="92" height="48" rx="4"/>'
        '<text class="h-teal-mono" x="24" y="200" style="font-size:8.5px;letter-spacing:.5px">RECALLED · T1</text>'
        '<polygon class="h-rule" points="24,228 58,228 66,212 32,212" style="stroke:var(--muted)"/>'
        '<polygon class="h-teal-area" points="98,206 52,218 58,224" style="fill-opacity:.25;stroke-width:1"/>'
        '<rect class="h-teal-fill" x="49" y="215" width="8" height="5"/>'
        f'<path class="h-teal" d="M58 184 L67 128" stroke-dasharray="3 3" style="stroke-width:1.3" marker-end="url(#arrow-{uid})"/>'
        '</g>'
    )


def _strip_row(uid):
    clusters = [(76, [28, 52, 76, 100, 124]), (196, [148, 172, 196, 244]),
                (316, [268, 292, 316, 340, 364]), (436, [388, 412, 436])]
    edges = " ".join(f"M{c} 330 L{d} 392" for c, ds in clusters for d in ds)
    edges += " M76 330 L196 330 M196 330 L316 330 M316 330 L436 330"
    nodes = "".join(f'<circle class="h-muted-fill" cx="{c}" cy="330" r="4"/>' for c, _ in clusters if c != 196)
    dots = "".join(f'<circle class="h-muted-fill" cx="{d}" cy="392" r="3"/>' for _, ds in clusters for d in ds)
    path = "M220 386 L199 336 C 262 290 440 296 460 384"
    return (
        '<g class="strip">'
        '<path class="h-teal" d="M220 250 L220 386" stroke-dasharray="2 3" style="stroke-width:1.2"/>'
        '<path class="h-teal" d="M460 386 L460 234" style="stroke-width:1.3"/>'
        '<text class="h-title" x="0" y="284">LIFELONG MEMORY</text>'
        f'<g class="ctx"><path class="h-rule" d="{edges}"/>{nodes}{dots}'
        '<path class="h-rule" d="M16 412 H470" style="stroke-width:1.2"/>'
        f'<path class="h-rule" d="M470 412 H744" stroke-dasharray="3 4" style="stroke-width:1.2" marker-end="url(#arrowm-{uid})"/>'
        '<text class="h-mono" x="744" y="434" text-anchor="end">lifetime →</text>'
        '<text class="h-mono" x="520" y="322" style="font-size:10px">Episodes are grouped into</text>'
        '<text class="h-mono" x="520" y="337" style="font-size:10px">higher-level memories over</text>'
        '<text class="h-mono" x="520" y="352" style="font-size:10px">the agent’s whole lifetime.</text>'
        '</g>'
        '<path class="h-teal" d="M196 330 L220 392"/>'
        '<circle class="h-teal-fill" cx="196" cy="330" r="4.5"/>'
        f'<path class="h-teal cue" d="{path}" stroke-dasharray="4 4"/>'
        '<circle class="h-teal-fill" cx="220" cy="392" r="5"/>'
        '<circle class="h-now" cx="460" cy="392" r="6"/>'
        '<text class="h-teal-mono" x="220" y="434" text-anchor="middle">T1 · kept</text>'
        '<text class="h-text-mono" x="460" y="434" text-anchor="middle">T2 · now</text>'
        '<text class="h-teal-mono" x="330" y="302" text-anchor="middle">recall</text>'
        '</g>'
    )


def _strip_stack(uid):
    clusters = [(50, [20, 35, 50, 65, 80]), (140, [110, 125, 140, 170]), (230, [200, 215, 230, 245])]
    edges = " ".join(f"M{c} 60 L{d} 112" for c, ds in clusters for d in ds) + " M50 60 L140 60 M140 60 L230 60"
    nodes = "".join(f'<circle class="h-muted-fill" cx="{c}" cy="60" r="4"/>' for c, _ in clusters if c != 140)
    dots = "".join(f'<circle class="h-muted-fill" cx="{d}" cy="112" r="2.6"/>' for _, ds in clusters for d in ds)
    path = "M155 106 L142 66 C 190 30 290 40 300 104"
    return (
        '<g class="strip" transform="translate(0,540)">'
        '<text class="h-title" x="0" y="20">LIFELONG MEMORY</text>'
        f'<g class="ctx"><path class="h-rule" d="{edges}"/>{nodes}{dots}'
        '<path class="h-rule" d="M10 130 H306" style="stroke-width:1.2"/>'
        f'<path class="h-rule" d="M306 130 H350" stroke-dasharray="3 4" style="stroke-width:1.2" marker-end="url(#arrowm-{uid})"/>'
        '<text class="h-mono" x="350" y="150" text-anchor="end" style="font-size:9px">lifetime →</text></g>'
        '<path class="h-teal" d="M140 60 L155 112"/>'
        '<circle class="h-teal-fill" cx="140" cy="60" r="4.5"/>'
        f'<path class="h-teal cue" d="{path}" stroke-dasharray="4 4"/>'
        '<circle class="h-teal-fill" cx="155" cy="112" r="4.5"/>'
        '<circle class="h-now" cx="300" cy="112" r="5.5"/>'
        '<text class="h-teal-mono" x="155" y="150" text-anchor="middle" style="font-size:9px">T1 · kept</text>'
        '<text class="h-text-mono" x="290" y="150" text-anchor="end" style="font-size:9px">T2 · now</text>'
        '<text class="h-teal-mono" x="222" y="34" text-anchor="middle" style="font-size:9px">recall</text>'
        '</g>'
    )


TITLE = "A quadrotor inspects the same solar panel twice and uses what it remembered"
DESC = ("First inspection: sun glare hides a damaged cell; a side view reveals it, and that view is kept "
        "as an episode in the agent's lifelong memory, where episodes are grouped into higher-level memories. "
        "Later inspection: the glare returns and a new tree partly blocks the old side view. The agent recalls "
        "the stored episode and considers a new, dashed viewing angle. The outcome is left open.")


def hero_svg(layout="row", uid="r", extra_class=""):
    stack = layout == "stack"
    vb = "-1 -1 362 702" if stack else "-1 -1 762 447"
    p2 = "translate(0,270)" if stack else "translate(400,0)"
    strip = _strip_stack(uid) if stack else _strip_row(uid)
    return (
        f'<svg class="{extra_class}" viewBox="{vb}" role="img" aria-labelledby="ht-{uid} hd-{uid}" '
        'xmlns="http://www.w3.org/2000/svg">'
        f'<title id="ht-{uid}">{TITLE}</title><desc id="hd-{uid}">{DESC}</desc>'
        '<defs>'
        f'<pattern id="hatch-{uid}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<line class="h-hatch-line" x1="0" y1="0" x2="0" y2="5"/></pattern>'
        f'<marker id="arrow-{uid}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        '<path class="h-teal-fill" d="M0 0 L8 4 L0 8 z"/></marker>'
        f'<marker id="arrowm-{uid}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">'
        '<path class="h-muted-fill" d="M0 0 L8 4 L0 8 z"/></marker>'
        '</defs>'
        + _panel1(uid) + _panel2(uid, p2) + strip +
        '</svg>'
    )


def legend_html(uid="lg"):
    return (
        '<div class="legend" aria-hidden="true">'
        '<span><svg width="22" height="10"><polygon class="h-view" points="0,5 22,0 22,10" style="fill-opacity:.12"/></svg>Current view</span>'
        '<span><svg width="22" height="10"><polygon class="h-teal-area" points="0,5 22,0 22,10" style="fill-opacity:.25;stroke-width:1.4"/></svg>Remembered</span>'
        '<span><svg width="22" height="10"><polygon class="h-teal" points="0,5 22,0 22,10" stroke-dasharray="3 2" style="stroke-width:1.3"/></svg>Candidate view</span>'
        f'<span><svg width="14" height="14"><defs><pattern id="hatch-{uid}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line class="h-hatch-line" x1="0" y1="0" x2="0" y2="5"/></pattern></defs>'
        f'<rect class="h-glare" x="1" y="1" width="12" height="12" fill="url(#hatch-{uid})"/></svg>Changed condition</span>'
        '</div>'
    )
