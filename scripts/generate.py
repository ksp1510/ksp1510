"""
Regenerates the profile artwork in assets/: the animated header, the project cards and the
stack panel. Edit the text below (header lines, cards, stack groups), then run:

    python3 scripts/generate.py

Plain Python 3, no dependencies. The SVGs avoid web fonts and fade-ins, so GitHub's image
proxy always shows them in full.
"""
import html
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
e = html.escape

# ---------- header ----------
lines = [
    "building Verse Studio, an AI studio for poets",
    "designing Spring Boot APIs since 2022",
    "one sign-in flow, every front-end framework",
    "turning messy workflows into tools people use",
]
N, SLOT = len(lines), 4.0
DUR = N * SLOT
CW = 12.0  # mono char width at 20px
term = []
for i, t in enumerate(lines):
    w = len(t) * CW
    a, b = i / N, (i + 1) / N
    type_end = a + (min(1.6, len(t) * 0.035) / DUR)
    hold = b - 0.6 / DUR
    kt = [0, a, type_end, hold, b, 1]
    kt = sorted(set(round(k, 4) for k in kt))
    def vals(z, full):
        m = {0: z, round(a, 4): z, round(type_end, 4): full, round(hold, 4): full, round(b, 4): z, 1: z}
        return ";".join(str(m[k]) for k in kt)
    keyt = ";".join(str(k) for k in kt)
    term.append(f'''
    <clipPath id="c{i}"><rect x="92" y="222" height="30" width="0">
      <animate attributeName="width" values="{vals(0, w)}" keyTimes="{keyt}" dur="{DUR}s" repeatCount="indefinite"/>
    </rect></clipPath>
    <text x="92" y="244" clip-path="url(#c{i})" font-family="{MONO}" font-size="20" fill="#e2e8f0">{e(t)}</text>
    <rect y="226" width="11" height="22" rx="2" fill="#34d399" opacity="0">
      <animate attributeName="x" values="{vals(94, 94 + w + 2)}" keyTimes="{keyt}" dur="{DUR}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="{';'.join('0' if (k < a or k >= b) else '1' for k in kt)}" keyTimes="{keyt}" calcMode="discrete" dur="{DUR}s" repeatCount="indefinite"/>
    </rect>''')

code = [
    [("const ", "#c084fc"), ("kishan", "#7dd3fc"), (" = {", "#e2e8f0")],
    [("  builds", "#e2e8f0"), (": ", "#94a3b8"), ('"end to end"', "#86efac"), (",", "#94a3b8")],
    [("  backend", "#e2e8f0"), (": ", "#94a3b8"), ('"Spring Boot"', "#86efac"), (",", "#94a3b8")],
    [("  frontend", "#e2e8f0"), (": [", "#94a3b8"), ('"Angular"', "#86efac"), (", ", "#94a3b8"), ('"React"', "#86efac"), ("],", "#94a3b8")],
    [("  cloud", "#e2e8f0"), (": ", "#94a3b8"), ('"AWS"', "#86efac"), (",", "#94a3b8")],
    [("  shipping", "#e2e8f0"), (": ", "#94a3b8"), ("true", "#fbbf24"), (",", "#94a3b8")],
    [("};", "#e2e8f0")],
]
code_svg = []
for i, parts in enumerate(code):
    spans = "".join(f'<tspan fill="{c}">{e(t)}</tspan>' for t, c in parts)
    code_svg.append(f'<text x="822" y="{104 + i * 23}" font-family="{MONO}" font-size="15" xml:space="preserve">{spans}</text>')

header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="Kishan Patel, Full Stack Developer in Toronto">
  <title>Kishan Patel · Full Stack Developer</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset="1" stop-color="#0f1a2e"/></linearGradient>
    <radialGradient id="g1"><stop offset="0" stop-color="#6366f1" stop-opacity=".55"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
    <radialGradient id="g2"><stop offset="0" stop-color="#10b981" stop-opacity=".40"/><stop offset="1" stop-color="#10b981" stop-opacity="0"/></radialGradient>
    <linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#e0e7ff"/><stop offset=".55" stop-color="#c7d2fe"/><stop offset="1" stop-color="#6ee7b7"/></linearGradient>
    <clipPath id="frame"><rect width="1200" height="300" rx="22"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="1200" height="300" fill="url(#bg)"/>
    <circle r="260" cx="180" cy="40" fill="url(#g1)">
      <animate attributeName="cx" values="180;320;180" dur="14s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="40;90;40" dur="11s" repeatCount="indefinite"/>
    </circle>
    <circle r="280" cx="1050" cy="280" fill="url(#g2)">
      <animate attributeName="cx" values="1050;900;1050" dur="16s" repeatCount="indefinite"/>
    </circle>
    <g stroke="#ffffff" stroke-opacity=".035">{"".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300"/>' for x in range(0, 1201, 40))}{"".join(f'<line x1="0" y1="{y}" x2="1200" y2="{y}"/>' for y in range(0, 301, 40))}</g>
  </g>
  <rect x=".5" y=".5" width="1199" height="299" rx="22" fill="none" stroke="#ffffff" stroke-opacity=".08"/>

  <text x="60" y="78" font-family="{MONO}" font-size="17" fill="#94a3b8">~/toronto <tspan fill="#64748b">on</tspan> <tspan fill="#c084fc">main</tspan></text>
  <text x="58" y="146" font-family="{SANS}" font-size="62" font-weight="800" fill="url(#name)" letter-spacing="-1">Kishan Patel</text>
  <text x="60" y="186" font-family="{SANS}" font-size="21" fill="#cbd5e1">Full Stack Developer <tspan fill="#475569">·</tspan> Java <tspan fill="#475569">·</tspan> Spring Boot <tspan fill="#475569">·</tspan> TypeScript <tspan fill="#475569">·</tspan> AWS</text>
  <text x="60" y="244" font-family="{MONO}" font-size="20" fill="#34d399">❯</text>
  {"".join(term)}

  <g>
    <rect x="800" y="46" width="356" height="214" rx="14" fill="#0b1222" fill-opacity=".85" stroke="#ffffff" stroke-opacity=".10"/>
    <circle cx="822" cy="68" r="5.5" fill="#f87171"/><circle cx="840" cy="68" r="5.5" fill="#fbbf24"/><circle cx="858" cy="68" r="5.5" fill="#34d399"/>
    <text x="1136" y="73" text-anchor="end" font-family="{MONO}" font-size="12" fill="#64748b">kishan.ts</text>
    {"".join(code_svg)}
  </g>
</svg>
'''
open(f"{OUT}/header.svg", "w").write(header)

# ---------- project cards ----------
def chip_row(items, x, y, color):
    out, cx = [], x
    for it in items:
        w = len(it) * 7.8 + 20
        out.append(f'<rect x="{cx}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="{color}" fill-opacity=".14" stroke="{color}" stroke-opacity=".35"/>'
                   f'<text x="{cx + w/2:.0f}" y="{y + 17.5}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#e2e8f0">{e(it)}</text>')
        cx += w + 8
    return "".join(out), cx

cards = [
    ("verse-studio", "Verse Studio", "AI creative studio for poets", "#818cf8", "2026",
     ["Write, refine and publish poetry in English, Gujarati and Hindi,", "with an AI companion that knows the library but keeps your voice."],
     ["Java 21", "Spring Boot", "Next.js", "MongoDB", "OpenAI"]),
    ("careertrackr", "CareerTrackr", "Job search tracker with résumé intelligence", "#34d399", "2025–26",
     ["Applications, interview stages and follow-ups in one place,", "with an LLM pipeline that reads and normalises résumés."],
     ["Spring Boot", "FastAPI", "Next.js", "AWS S3", "Docker"]),
    ("loan-tracker", "Loan Application Tracker", "Built from inside a lending business", "#fbbf24", "2024–25",
     ["Tracked 20–50 live loan applications end to end and saved", "about 10 hours of manual processing every week."],
     ["Angular 18", "FastAPI", "MongoDB", "AWS S3"]),
    ("auth-stack", "Auth Stack", "One sign-in SDK, every front-end framework", "#f472b6", "2026",
     ["The same Auth0 + PKCE sign-in in 19 reference apps, from", "Angular and React to Svelte, Qwik and jQuery, on one SDK."],
     ["TypeScript", "pnpm", "Auth0", "OAuth 2.0 / OIDC"]),
]
for slug, title, tag, color, year, desc, stack in cards:
    chips, _ = chip_row(stack, 34, 196, color)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="590" height="250" viewBox="0 0 590 250" role="img" aria-label="{e(title)}: {e(tag)}">
  <title>{e(title)}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f172a"/><stop offset="1" stop-color="#0b1020"/></linearGradient>
    <radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{color}" stop-opacity=".28"/><stop offset=".6" stop-color="{color}" stop-opacity="0"/></radialGradient>
  </defs>
  <rect x=".5" y=".5" width="589" height="249" rx="18" fill="url(#bg)" stroke="{color}" stroke-opacity=".35"/>
  <rect x=".5" y=".5" width="589" height="249" rx="18" fill="url(#glow)">
    <animate attributeName="opacity" values=".6;1;.6" dur="6s" repeatCount="indefinite"/>
  </rect>
  <rect x="0" y="34" width="5" height="54" rx="2.5" fill="{color}"/>
  <text x="34" y="62" font-family="{SANS}" font-size="27" font-weight="800" fill="#f8fafc">{e(title)}</text>
  <text x="556" y="60" text-anchor="end" font-family="{MONO}" font-size="13" fill="{color}">{e(year)}</text>
  <text x="34" y="90" font-family="{SANS}" font-size="16" font-weight="600" fill="{color}">{e(tag)}</text>
  <text x="34" y="132" font-family="{SANS}" font-size="15.5" fill="#cbd5e1">{e(desc[0])}</text>
  <text x="34" y="156" font-family="{SANS}" font-size="15.5" fill="#cbd5e1">{e(desc[1])}</text>
  {chips}
</svg>
'''
    open(f"{OUT}/{slug}.svg", "w").write(svg)

# ---------- stack ----------
groups = [
    ("Back end", "#818cf8", ["Java", "Spring Boot", "FastAPI", "Node.js", "REST", "OAuth 2.0 / OIDC", "JWT"]),
    ("Front end", "#34d399", ["TypeScript", "Angular", "React", "Next.js", "Tailwind CSS"]),
    ("Data", "#fbbf24", ["MongoDB", "PostgreSQL", "MySQL", "AWS RDS"]),
    ("Cloud & delivery", "#f472b6", ["AWS", "EC2", "Lambda", "S3", "Docker", "CI/CD"]),
    ("Practice", "#7dd3fc", ["TDD", "Swagger / OpenAPI", "Postman", "Agile", "Jira"]),
]
rows = []
for i, (label, color, items) in enumerate(groups):
    y = 34 + i * 48
    chips, _ = chip_row(items, 230, y, color)
    rows.append(f'<g>'
                f'<circle cx="44" cy="{y + 13}" r="5" fill="{color}"/>'
                f'<text x="60" y="{y + 18.5}" font-family="{SANS}" font-size="16" font-weight="700" fill="#e2e8f0">{e(label)}</text>{chips}</g>')
stack = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{34 + len(groups) * 48 + 18}" viewBox="0 0 1200 {34 + len(groups) * 48 + 18}" role="img" aria-label="Tech stack">
  <title>Tech stack</title>
  <rect x=".5" y=".5" width="1199" height="{34 + len(groups) * 48 + 17}" rx="18" fill="#0b1020" stroke="#ffffff" stroke-opacity=".08"/>
  {"".join(rows)}
</svg>
'''
open(f"{OUT}/stack.svg", "w").write(stack)
print("ok")
