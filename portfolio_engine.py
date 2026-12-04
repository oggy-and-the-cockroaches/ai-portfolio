from __future__ import annotations

import html
import re
from typing import Any

from ai import extract_json_payload, genai

THEMES: dict[str, dict[str, str]] = {
    "obsidian": {
        "name": "Obsidian Glass",
        "bg": "#090d16",
        "surface": "rgba(17, 24, 39, 0.72)",
        "border": "rgba(148, 163, 184, 0.16)",
        "text": "#f1f5f9",
        "muted": "#94a3b8",
        "default_accent": "#38bdf8",
        "secondary": "#818cf8",
        "font": "'Inter', system-ui, -apple-system, sans-serif",
    },
    "minimal": {
        "name": "Editorial Minimal",
        "bg": "#fafaf9",
        "surface": "#ffffff",
        "border": "#e7e5e4",
        "text": "#1c1917",
        "muted": "#57534e",
        "default_accent": "#0f766e",
        "secondary": "#0284c7",
        "font": "'Georgia', 'Times New Roman', serif",
    },
    "terminal": {
        "name": "Cyber Terminal",
        "bg": "#050807",
        "surface": "#0b120e",
        "border": "rgba(34, 197, 94, 0.25)",
        "text": "#dcfce7",
        "muted": "#86efac",
        "default_accent": "#22c55e",
        "secondary": "#10b981",
        "font": "'JetBrains Mono', 'Fira Code', monospace",
    },
    "bento": {
        "name": "Bento Studio",
        "bg": "#0f1014",
        "surface": "#181a20",
        "border": "rgba(255, 255, 255, 0.09)",
        "text": "#f8fafc",
        "muted": "#a1a1aa",
        "default_accent": "#f97316",
        "secondary": "#ec4899",
        "font": "'Plus Jakarta Sans', system-ui, sans-serif",
    },
    "aurora": {
        "name": "Aurora Gradient",
        "bg": "#070514",
        "surface": "rgba(24, 18, 48, 0.68)",
        "border": "rgba(192, 132, 252, 0.22)",
        "text": "#f5f3ff",
        "muted": "#c4b5fd",
        "default_accent": "#a855f7",
        "secondary": "#2dd4bf",
        "font": "'Inter', system-ui, -apple-system, sans-serif",
    },
}

_HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


def _clean_str(val: Any, default: str = "") -> str:
    if val is None:
        return default
    return str(val).strip()


def _safe_url(url: str) -> str:
    url = url.strip()
    if not url:
        return ""
    if url.startswith(("https://", "http://", "mailto:")):
        return url
    return f"https://{url}"


def normalize_details(raw: dict[str, Any]) -> dict[str, Any]:
    """Normalize incoming JSON or form payload into a clean, consistent structure."""
    contact_raw = raw.get("contact") if isinstance(raw.get("contact"), dict) else {}
    email = _clean_str(contact_raw.get("email") or raw.get("email"))
    linkedin = _safe_url(_clean_str(contact_raw.get("linkedin") or raw.get("linkedin")))
    github = _safe_url(_clean_str(contact_raw.get("github") or raw.get("github")))
    website = _safe_url(_clean_str(contact_raw.get("website") or raw.get("website")))
    twitter = _safe_url(_clean_str(contact_raw.get("twitter") or raw.get("twitter")))

    theme = _clean_str(raw.get("theme"), "obsidian").lower()
    if theme not in THEMES:
        theme = "obsidian"

    accent = _clean_str(raw.get("accent"), THEMES[theme]["default_accent"])
    if not _HEX_COLOR_RE.match(accent):
        accent = THEMES[theme]["default_accent"]

    skills_raw = raw.get("skills", "")
    if isinstance(skills_raw, list):
        skills_list = [_clean_str(s) for s in skills_raw if _clean_str(s)]
    else:
        skills_list = [s.strip() for s in str(skills_raw).split(",") if s.strip()]

    projects: list[dict[str, str]] = []
    for item in raw.get("projects") or []:
        if not isinstance(item, dict):
            continue
        p_name = _clean_str(item.get("name"))
        if not p_name:
            continue
        projects.append(
            {
                "name": p_name,
                "description": _clean_str(item.get("description")),
                "tech": _clean_str(item.get("tech")),
                "url": _safe_url(_clean_str(item.get("url"))),
                "repo": _safe_url(_clean_str(item.get("repo"))),
                "year": _clean_str(item.get("year")),
            }
        )

    experience: list[dict[str, str]] = []
    for item in raw.get("experience") or []:
        if not isinstance(item, dict):
            continue
        role = _clean_str(item.get("role"))
        company = _clean_str(item.get("company"))
        if not (role or company):
            continue
        experience.append(
            {
                "role": role,
                "company": company,
                "period": _clean_str(item.get("period")),
                "summary": _clean_str(item.get("summary")),
            }
        )

    return {
        "name": _clean_str(raw.get("name"), "Alex Rivera"),
        "title": _clean_str(raw.get("title"), "Full-Stack Software Engineer"),
        "tagline": _clean_str(
            raw.get("tagline"),
            "Designing resilient systems and crisp, human-centered interfaces.",
        ),
        "location": _clean_str(raw.get("location")),
        "availability": _clean_str(raw.get("availability"), "Open to opportunities"),
        "about": _clean_str(
            raw.get("about"),
            "I build fast, accessible web applications and developer tools from concept to production.",
        ),
        "skills": ", ".join(skills_list),
        "skills_list": skills_list,
        "theme": theme,
        "accent": accent,
        "contact": {
            "email": email,
            "linkedin": linkedin,
            "github": github,
            "website": website,
            "twitter": twitter,
        },
        "projects": projects,
        "experience": experience,
    }


def build_final_query(details: dict[str, Any]) -> str:
    """Construct the detailed prompt for Gemini portfolio generation."""
    norm = normalize_details(details)
    theme_meta = THEMES[norm["theme"]]

    lines = [
        "Create a visually stunning, modern, responsive, accessible single-file HTML portfolio website.",
        f"- Design Theme: {theme_meta['name']} (primary accent {norm['accent']}, background {theme_meta['bg']})",
        f"- Name: {norm['name']}",
        f"- Title: {norm['title']}",
        f"- Tagline: {norm['tagline']}",
    ]
    if norm["location"]:
        lines.append(f"- Location: {norm['location']}")
    if norm["availability"]:
        lines.append(f"- Availability Badge: {norm['availability']}")
    lines.append(
        f"- About Me (professionally polish and expand while keeping factual): {norm['about']}"
    )
    if norm["skills"]:
        lines.append(f"- Skills: {norm['skills']}")

    contact_parts = []
    for label, key in [
        ("Email", "email"),
        ("LinkedIn", "linkedin"),
        ("GitHub", "github"),
        ("Website", "website"),
        ("Twitter/X", "twitter"),
    ]:
        val = norm["contact"].get(key)
        if val:
            contact_parts.append(f"{label} ({val})")
    if contact_parts:
        lines.append(f"- Contact: {', '.join(contact_parts)}")

    if norm["experience"]:
        lines.append("\n- Experience:")
        for exp in norm["experience"]:
            lines.append(
                f"  - {exp['role']} at {exp['company']} ({exp['period']}): {exp['summary']}"
            )

    if norm["projects"]:
        lines.append("\n- Projects:")
        for idx, p in enumerate(norm["projects"], start=1):
            lines.append(f"  - Project {idx}: {p['name']}")
            if p["description"]:
                lines.append(f"    Description: {p['description']}")
            if p["tech"]:
                lines.append(f"    Technologies: {p['tech']}")
            if p["url"]:
                lines.append(f"    Live URL: {p['url']}")
            if p["repo"]:
                lines.append(f"    Repo URL: {p['repo']}")

    lines.append(
        """
Return ONLY a valid JSON object with this exact schema (no markdown fences or commentary):
{
  "info": null,
  "code": "<!DOCTYPE html>...complete single-file HTML with inline CSS and JS..."
}"""
    )
    return "\n".join(lines)


def render_offline_portfolio(details: dict[str, Any]) -> str:
    """Render a polished, responsive, animated single-file HTML portfolio without external APIs."""
    d = normalize_details(details)
    t = THEMES[d["theme"]]
    accent = d["accent"]

    esc = html.escape
    name = esc(d["name"])
    title = esc(d["title"])
    tagline = esc(d["tagline"])
    location = esc(d["location"])
    availability = esc(d["availability"])
    about = esc(d["about"]).replace("\n", "<br>")

    skills_html = "".join(
        f'<span class="skill-chip">{esc(skill)}</span>'
        for skill in (d["skills_list"] or ["Python", "TypeScript", "System Design"])
    )

    projects_html_parts: list[str] = []
    for p in d["projects"]:
        tech_badges = "".join(
            f'<span class="tech-tag">{esc(tag.strip())}</span>'
            for tag in p["tech"].split(",")
            if tag.strip()
        )
        links = []
        if p["url"]:
            links.append(
                f'<a class="proj-link" href="{esc(p["url"])}" target="_blank" rel="noopener noreferrer">Live Demo &rarr;</a>'
            )
        if p["repo"]:
            links.append(
                f'<a class="proj-link" href="{esc(p["repo"])}" target="_blank" rel="noopener noreferrer">Source Code &rarr;</a>'
            )
        year_badge = f'<span class="proj-year">{esc(p["year"])}</span>' if p["year"] else ""
        projects_html_parts.append(
            f"""
            <article class="card project-card reveal">
                <div class="card-top">
                    <h3>{esc(p["name"])}</h3>
                    {year_badge}
                </div>
                <p class="card-desc">{esc(p["description"])}</p>
                <div class="tech-row">{tech_badges}</div>
                <div class="proj-links">{''.join(links)}</div>
            </article>"""
        )

    if not projects_html_parts:
        projects_html_parts.append(
            """
            <article class="card project-card reveal">
                <div class="card-top"><h3>Featured Work</h3><span class="proj-year">2026</span></div>
                <p class="card-desc">Add your projects in the studio editor to showcase your architecture, impact, and live links here.</p>
                <div class="tech-row"><span class="tech-tag">Architecture</span><span class="tech-tag">UI/UX</span></div>
            </article>"""
        )

    exp_section = ""
    if d["experience"]:
        exp_items = []
        for exp in d["experience"]:
            exp_items.append(
                f"""
                <div class="timeline-item reveal">
                    <div class="timeline-meta">
                        <strong>{esc(exp["role"])}</strong>
                        <span class="muted">{esc(exp["company"])}</span>
                    </div>
                    <span class="period">{esc(exp["period"])}</span>
                    <p>{esc(exp["summary"])}</p>
                </div>"""
            )
        exp_section = f"""
        <section id="experience" class="section">
            <h2 class="section-title">Experience</h2>
            <div class="timeline">{''.join(exp_items)}</div>
        </section>"""

    contact_links = []
    c = d["contact"]
    if c["email"]:
        contact_links.append(f'<a class="btn btn-primary" href="mailto:{esc(c["email"])}">Email Me</a>')
    if c["github"]:
        contact_links.append(
            f'<a class="btn btn-ghost" href="{esc(c["github"])}" target="_blank" rel="noopener noreferrer">GitHub</a>'
        )
    if c["linkedin"]:
        contact_links.append(
            f'<a class="btn btn-ghost" href="{esc(c["linkedin"])}" target="_blank" rel="noopener noreferrer">LinkedIn</a>'
        )
    if c["website"]:
        contact_links.append(
            f'<a class="btn btn-ghost" href="{esc(c["website"])}" target="_blank" rel="noopener noreferrer">Website</a>'
        )
    if c["twitter"]:
        contact_links.append(
            f'<a class="btn btn-ghost" href="{esc(c["twitter"])}" target="_blank" rel="noopener noreferrer">X / Twitter</a>'
        )

    avail_html = f'<span class="badge"><span class="dot"></span>{availability}</span>' if availability else ""
    loc_html = f'<span class="loc">{location}</span>' if location else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{name} &mdash; {title}</title>
<style>
  :root {{
    --bg: {t["bg"]};
    --surface: {t["surface"]};
    --border: {t["border"]};
    --text: {t["text"]};
    --muted: {t["muted"]};
    --accent: {accent};
    --secondary: {t["secondary"]};
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    font-family: {t["font"]};
    background: var(--bg);
    color: var(--text);
    line-height: 1.65;
    overflow-x: hidden;
  }}
  .glow {{
    position: fixed;
    inset: -20% auto auto 50%;
    width: 720px;
    height: 720px;
    transform: translateX(-50%);
    background: radial-gradient(circle, color-mix(in srgb, var(--accent) 22%, transparent), transparent 68%);
    pointer-events: none;
    z-index: 0;
  }}
  .wrap {{ position: relative; z-index: 1; max-width: 1040px; margin: 0 auto; padding: 0 24px; }}
  nav {{
    position: sticky;
    top: 0;
    z-index: 50;
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    background: color-mix(in srgb, var(--bg) 82%, transparent);
    border-bottom: 1px solid var(--border);
  }}
  .nav-inner {{
    max-width: 1040px;
    margin: 0 auto;
    padding: 16px 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
  }}
  .brand {{ font-weight: 700; letter-spacing: -0.02em; color: var(--text); text-decoration: none; }}
  .nav-links {{ display: flex; gap: 22px; flex-wrap: wrap; }}
  .nav-links a {{ color: var(--muted); text-decoration: none; font-size: 0.92rem; transition: color 0.2s; }}
  .nav-links a:hover {{ color: var(--accent); }}
  .hero {{ padding: 88px 0 64px; }}
  .meta-row {{ display: flex; align-items: center; gap: 14px; flex-wrap: wrap; margin-bottom: 20px; }}
  .badge {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 14px;
    border-radius: 999px;
    background: color-mix(in srgb, var(--accent) 14%, transparent);
    border: 1px solid color-mix(in srgb, var(--accent) 35%, transparent);
    color: var(--accent);
    font-size: 0.85rem;
    font-weight: 600;
  }}
  .dot {{ width: 8px; height: 8px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 10px var(--accent); }}
  .loc {{ color: var(--muted); font-size: 0.9rem; }}
  h1 {{
    font-size: clamp(2.4rem, 5.5vw, 4.2rem);
    line-height: 1.08;
    letter-spacing: -0.03em;
    margin-bottom: 14px;
  }}
  .role {{
    font-size: clamp(1.15rem, 2.5vw, 1.55rem);
    background: linear-gradient(120deg, var(--accent), var(--secondary));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 700;
    margin-bottom: 18px;
  }}
  .tagline {{ max-width: 680px; color: var(--muted); font-size: 1.12rem; margin-bottom: 30px; }}
  .cta-row {{ display: flex; gap: 12px; flex-wrap: wrap; }}
  .btn {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 11px 22px;
    border-radius: 10px;
    font-weight: 600;
    font-size: 0.95rem;
    text-decoration: none;
    transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s;
  }}
  .btn-primary {{ background: var(--accent); color: #090d16; }}
  .btn-primary:hover {{ transform: translateY(-2px); box-shadow: 0 10px 26px color-mix(in srgb, var(--accent) 35%, transparent); }}
  .btn-ghost {{ background: var(--surface); color: var(--text); border: 1px solid var(--border); }}
  .btn-ghost:hover {{ border-color: var(--accent); transform: translateY(-2px); }}
  .section {{ padding: 52px 0; border-top: 1px solid var(--border); }}
  .section-title {{ font-size: 1.5rem; margin-bottom: 24px; letter-spacing: -0.02em; }}
  .about-text {{ max-width: 760px; color: var(--muted); font-size: 1.05rem; }}
  .skills-grid {{ display: flex; flex-wrap: wrap; gap: 10px; }}
  .skill-chip {{
    padding: 8px 14px;
    border-radius: 999px;
    background: var(--surface);
    border: 1px solid var(--border);
    font-size: 0.9rem;
    font-weight: 500;
  }}
  .projects-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 20px;
  }}
  .card {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 24px;
    transition: transform 0.25s, border-color 0.25s;
  }}
  .card:hover {{ transform: translateY(-4px); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }}
  .card-top {{ display: flex; justify-content: space-between; align-items: baseline; gap: 10px; margin-bottom: 10px; }}
  .proj-year {{ font-size: 0.82rem; color: var(--muted); }}
  .card-desc {{ color: var(--muted); font-size: 0.95rem; margin-bottom: 16px; }}
  .tech-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }}
  .tech-tag {{
    font-size: 0.78rem;
    padding: 4px 10px;
    border-radius: 6px;
    background: color-mix(in srgb, var(--accent) 12%, transparent);
    color: var(--accent);
    font-weight: 600;
  }}
  .proj-links {{ display: flex; gap: 16px; flex-wrap: wrap; }}
  .proj-link {{ color: var(--text); font-size: 0.88rem; font-weight: 600; text-decoration: none; }}
  .proj-link:hover {{ color: var(--accent); }}
  .timeline {{ display: grid; gap: 16px; }}
  .timeline-item {{
    padding: 20px;
    border-radius: 14px;
    background: var(--surface);
    border: 1px solid var(--border);
  }}
  .timeline-meta {{ display: flex; gap: 10px; flex-wrap: wrap; align-items: baseline; }}
  .period {{ display: inline-block; margin: 4px 0 8px; font-size: 0.84rem; color: var(--accent); }}
  .muted {{ color: var(--muted); }}
  footer {{ padding: 40px 0 56px; border-top: 1px solid var(--border); color: var(--muted); font-size: 0.9rem; text-align: center; }}
  .reveal {{ opacity: 0; transform: translateY(14px); transition: opacity 0.55s ease, transform 0.55s ease; }}
  .reveal.visible {{ opacity: 1; transform: none; }}
</style>
</head>
<body>
  <div class="glow"></div>
  <nav>
    <div class="nav-inner">
      <a class="brand" href="#top">{name}</a>
      <div class="nav-links">
        <a href="#about">About</a>
        <a href="#skills">Skills</a>
        <a href="#projects">Projects</a>
        <a href="#contact">Contact</a>
      </div>
    </div>
  </nav>
  <main id="top" class="wrap">
    <section class="hero">
      <div class="meta-row">{avail_html}{loc_html}</div>
      <h1>{name}</h1>
      <div class="role">{title}</div>
      <p class="tagline">{tagline}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#projects">View Projects</a>
        <a class="btn btn-ghost" href="#contact">Get in Touch</a>
      </div>
    </section>

    <section id="about" class="section reveal">
      <h2 class="section-title">About</h2>
      <p class="about-text">{about}</p>
    </section>

    <section id="skills" class="section reveal">
      <h2 class="section-title">Skills &amp; Stack</h2>
      <div class="skills-grid">{skills_html}</div>
    </section>

    <section id="projects" class="section">
      <h2 class="section-title">Selected Projects</h2>
      <div class="projects-grid">{''.join(projects_html_parts)}</div>
    </section>
    {exp_section}
    <section id="contact" class="section reveal">
      <h2 class="section-title">Let&rsquo;s Connect</h2>
      <div class="cta-row">{''.join(contact_links) or '<span class="muted">Add contact links in the studio editor.</span>'}</div>
    </section>
  </main>
  <footer>&copy; 2026 {name}. Built with AI Portfolio Studio.</footer>
  <script>
    const observer = new IntersectionObserver((entries) => {{
      entries.forEach((entry) => {{
        if (entry.isIntersecting) entry.target.classList.add('visible');
      }});
    }}, {{ threshold: 0.1 }});
    document.querySelectorAll('.reveal').forEach((el) => observer.observe(el));
  </script>
</body>
</html>"""


def generate_portfolio(details: dict[str, Any], *, use_ai: bool = True) -> dict[str, Any]:
    """Generate portfolio HTML using Gemini AI when available, with graceful Studio fallback."""
    normalized = normalize_details(details)
    warning: str | None = None

    if use_ai:
        client = genai()
        if client.is_configured:
            prompt = build_final_query(normalized)
            raw_response = client.ai(prompt, json_mode=True)
            if raw_response:
                parsed = extract_json_payload(raw_response)
                if parsed and isinstance(parsed.get("code"), str) and parsed["code"].strip():
                    return {
                        "success": True,
                        "mode": "ai",
                        "message": "Generated with Gemini AI.",
                        "html_code": parsed["code"],
                    }
                warning = "AI response could not be parsed cleanly; used Studio Engine fallback."
            else:
                warning = client.last_error or "Gemini AI unavailable; used Studio Engine fallback."
        else:
            warning = "GEMINI_API not configured; generated locally with Studio Engine."

    html_code = render_offline_portfolio(normalized)
    return {
        "success": True,
        "mode": "studio",
        "message": "Portfolio generated with Studio Engine.",
        "warning": warning,
        "html_code": html_code,
    }
