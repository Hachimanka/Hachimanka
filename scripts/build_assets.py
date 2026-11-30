#!/usr/bin/env python3
"""Generates every SVG in assets/ (dark + light) and README.md.

Run from the repo root:  python3 scripts/build_assets.py
Edit the CONTENT section below, re-run, commit.
"""
import os
import textwrap
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")

THEMES = {
    "dark": dict(bg="#0d1117", panel="#11161d", line="#222b38", fg="#e6edf3",
                 mute="#8b949e", acc="#6b8afd", dot="#2a3441", ok="#3fb950"),
    "light": dict(bg="#f6f8fa", panel="#f6f8fa", line="#d0d7de", fg="#1f2328",
                  mute="#59636e", acc="#3b5bdb", dot="#d0d7de", ok="#1a7f37"),
}

MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
W = 880  # matches GitHub's README column, so text stays 1:1 on desktop


def svg(w, h, body, label, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
            f'<defs>{defs}</defs>{body}</svg>\n')


def t(x, y, s, size=14, fill="fg", font=SANS, weight=400, anchor="start", ls=0):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{{{fill}}}" text-anchor="{anchor}" '
            f'letter-spacing="{ls}">{escape(s)}</text>')


def card(w, h):
    return (f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" '
            f'fill="{{panel}}" stroke="{{line}}"/>')


# ---------------------------------------------------------------- pieces
def header(num, title):
    body = (t(2, 36, num, 14, "acc", MONO) +
            t(34, 38, title, 26, "fg", SANS, 700, ls=-0.5) +
            f'<line x1="{44 + len(title) * 15}" y1="30" x2="{W}" y2="30" stroke="{{line}}"/>')
    return svg(W, 56, body, title)


def experience(role, org, text):
    lines = textwrap.wrap(text, 74)
    h = max(112, 62 + 22 * len(lines))
    body = card(W, h)
    body += '<rect x="0" y="22" width="4" height="30" rx="2" fill="{acc}"/>'
    body += t(28, 46, role, 20, "fg", SANS, 700, ls=-0.3)
    body += t(28, 72, org, 14, "acc", MONO)
    for i, ln in enumerate(lines):
        body += t(290, 46 + 22 * i, ln, 15, "mute")
    return svg(W, h + 12, body, f"{role}, {org}. {text}"), h


def stack(rows):
    body, y = "", 0
    for label, items in rows:
        body += t(2, y + 24, label.lower(), 13, "mute", MONO)
        x = 130
        for it in items:
            cw = len(it) * 8 + 24
            body += (f'<rect x="{x}" y="{y+4}" width="{cw}" height="28" rx="14" fill="{{panel}}" stroke="{{line}}"/>'
                     + t(x + cw / 2, y + 23, it, 13, "fg", MONO, anchor="middle"))
            x += cw + 8
        y += 44
    return svg(W, y, body, "Stack: " + "; ".join(f"{a}: {', '.join(b)}" for a, b in rows))


def now(rows):
    h = 36 + 34 * len(rows)
    body = card(W, h)
    for c in ("#ff5f57", "#febc2e", "#28c840"):
        pass  # no mac-window dots: keep it plain
    for i, (k, v) in enumerate(rows):
        y = 40 + 34 * i
        body += t(28, y, k, 14, "mute", MONO)
        body += t(150, y, v, 14, "fg", MONO)
    body += ('<circle cx="{W2}" cy="26" r="4" fill="{ok}">'
             '<animate attributeName="opacity" values="1;.25;1" dur="2.4s" repeatCount="indefinite"/></circle>'
             ).replace("{W2}", str(W - 28))
    return svg(W, h, body, "Now: " + "; ".join(f"{k} {v}" for k, v in rows))


def project(name, tag, text, tags):
    cw, h = 432, 188
    lines = textwrap.wrap(text, 50)[:3]
    body = card(cw, h)
    body += t(24, 40, name, 21, "fg", SANS, 700, ls=-0.4)
    body += t(cw - 24, 38, tag + " ↗", 12, "acc", MONO, anchor="end")
    for i, ln in enumerate(lines):
        body += t(24, 72 + 21 * i, ln, 14, "mute")
    body += f'<line x1="24" y1="{h-46}" x2="{cw-24}" y2="{h-46}" stroke="{{line}}"/>'
    body += t(24, h - 20, tags, 12, "acc", MONO)
    return svg(cw, h + 12, body, f"{name}. {text}")


def footer(text):
    body = f'<line x1="0" y1="20" x2="{W}" y2="20" stroke="{{line}}"/>'
    body += t(W / 2, 58, text, 14, "mute", MONO, anchor="middle")
    return svg(W, 80, body, text)


# ---------------------------------------------------------------- CONTENT
EXPERIENCE = [
    ("IoT Intern", "NTV360",
     "Working on the player side of NTV360's indoor digital signage: the Raspberry Pi devices that run the content on screen."),
    ("Freelance Developer", "Aznar Shipping Corp.",
     "Contracted to build their internal requisition tool: a digital version of the paper supply-requisition slip with "
     "role-based submission, approval, purchasing and inventory-release workflows, an audit log and email notifications. "
     "React, TypeScript, Supabase. Private, company-internal."),
]
STACK = [
    ("Languages", ["Java", "C", "C++", "C#", "Python", "TypeScript", "JavaScript"]),
    ("Frontend", ["React", "HTML", "CSS", "Figma"]),
    ("Data", ["Firebase", "Supabase", "MongoDB", "MySQL"]),
    ("Tooling", ["Arduino", "Raspberry Pi", "Git", "GitHub Actions", "Vercel"]),
]
NOW = [
    ("building", "Lemivon, TecnnecT"),
    ("interning", "NTV360, Raspberry Pi signage players"),
    ("freelance", "Aznar Shipping, internal requisition tool"),
    ("learning", "React, TypeScript, Firebase, Supabase, MongoDB"),
]
PROJECTS = [  # (name, link label, url, description, tags)
    ("Lemivon", "live", "https://study-taa.vercel.app",
     "AI-powered study platform that helps users organize materials and improve learning efficiency.",
     "backend / api integration / database"),
    ("TecnnecT", "live", "https://teknnect-1c19d.web.app",
     "Campus web app for rentals, lost and found, and messaging. Led development end to end.",
     "system design / auth / real-time"),
    ("TLC Engine", "live", "https://tlc-engine.vercel.app",
     "Multi-tenant platform for academic workload management, with role-based access and per-organization environments.",
     "multi-tenant / rbac / full-stack"),
    ("StudyTa", "source", "https://github.com/Hachimanka/StudyTaa",
     "Web study platform for organizing notes and reviewing lessons.",
     "backend / frontend"),
]
FOOTER = "Passion powers my work, curiosity shapes my innovation."


# ---------------------------------------------------------------- build
def write(name, make):
    for mode, c in THEMES.items():
        s = make()
        for k, v in c.items():
            s = s.replace("{" + k + "}", v)
        with open(os.path.join(OUT, f"{name}-{mode}.svg"), "w") as f:
            f.write(s)


def pic(name, alt, extra=""):
    return (f'<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">\n'
            f'  <img src="assets/{name}-light.svg" alt="{escape(alt, {chr(34): "&quot;"})}" {extra}>\n</picture>')


def main():
    os.makedirs(OUT, exist_ok=True)
    write("h-now", lambda: header("00", "Now"))
    write("h-experience", lambda: header("01", "Experience"))
    write("h-stack", lambda: header("02", "Stack"))
    write("h-work", lambda: header("03", "Selected work"))
    write("h-activity", lambda: header("04", "Activity"))
    write("now", lambda: now(NOW))
    write("stack", lambda: stack(STACK))
    write("footer", lambda: footer(FOOTER))
    for i, (r, o, d) in enumerate(EXPERIENCE):
        write(f"exp-{i}", lambda r=r, o=o, d=d: experience(r, o, d)[0])
    for i, (n, tag, _, d, tg) in enumerate(PROJECTS):
        write(f"proj-{i}", lambda n=n, tag=tag, d=d, tg=tg: project(n, tag, d, tg))

    parts = [pic("banner", "Leonard Forrosuelo, backend-leaning full-stack developer", 'width="100%"'), ""]
    parts += ['[Portfolio](https://myblog-psi-pied.vercel.app/) &nbsp;/&nbsp; '
              '[LinkedIn](https://linkedin.com/in/leonard-forrosuelo-6411933a3) &nbsp;/&nbsp; '
              '[Facebook](https://web.facebook.com/forrosueloleonard.lape)', ""]
    parts += ["I'm a Computer Engineering student at CIT-U who mostly works on the backend side of things: APIs, "
              "databases, authentication and real-time messaging. I'm currently an IoT intern at NTV360 and do "
              "freelance work for Aznar Shipping Corporation. I also lead development on "
              "[Lemivon](https://myblog-psi-pied.vercel.app/projects/lemivon), an AI-powered study platform, and "
              "[TecnnecT](https://myblog-psi-pied.vercel.app/projects/tecnnect), a campus rentals and "
              "lost-and-found app.", "",
              "Member of the Google Developer's Club (2025 to present) and the Committee on Internal Affairs, "
              "Institute of Computer Engineers.", ""]
    parts += [pic("h-now", "Now"), "", pic("now", "Now", 'width="100%"'), ""]
    parts += [pic("h-experience", "Experience"), ""]
    for i, (r, o, _) in enumerate(EXPERIENCE):
        parts += [pic(f"exp-{i}", f"{r}, {o}", 'width="100%"'), ""]
    parts += [pic("h-stack", "Stack"), "", pic("stack", "Stack", 'width="100%"'), ""]
    parts += [pic("h-work", "Selected work"), ""]
    cards = []
    for i, (n, tag, url, _, _) in enumerate(PROJECTS):
        img = pic(f"proj-{i}", n, 'width="49%"')
        cards.append(f'<a href="{url}">\n{img}\n</a>')
    parts += ["\n".join(cards[0:2]), "", "\n".join(cards[2:4]), ""]
    parts += [pic("h-activity", "Activity"), ""]
    parts += ['<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Hachimanka/Hachimanka/output/github-contribution-grid-snake-dark.svg">\n'
              '  <img alt="Contribution graph" src="https://raw.githubusercontent.com/Hachimanka/Hachimanka/output/github-contribution-grid-snake.svg" width="100%">\n</picture>', ""]
    st = "https://github-stats-extended.vercel.app/api"
    dk = "hide_border=true&bg_color=0d1117&title_color=6b8afd&icon_color=6b8afd&text_color=c9d1d9"
    lt = "hide_border=true&bg_color=f6f8fa&title_color=3b5bdb&icon_color=3b5bdb&text_color=3d444d"
    parts += ['<p>',
              f'  <picture><source media="(prefers-color-scheme: dark)" srcset="{st}?username=Hachimanka&{dk}&hide_title=true&show_icons=true">'
              f'<img src="{st}?username=Hachimanka&{lt}&hide_title=true&show_icons=true" width="49%" alt="GitHub stats"></picture>',
              f'  <picture><source media="(prefers-color-scheme: dark)" srcset="{st}/top-langs?username=Hachimanka&layout=compact&{dk}">'
              f'<img src="{st}/top-langs?username=Hachimanka&layout=compact&{lt}" width="49%" alt="Top languages"></picture>',
              '</p>', ""]
    parts += [pic("footer", FOOTER, 'width="100%"'), ""]
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write("\n".join(parts))


if __name__ == "__main__":
    main()
