(() => {
  const STORAGE_KEY = "ai_portfolio_studio_v2";
  const GEMINI_KEY_STORAGE = "ai_portfolio_gemini_key";

  const THEMES = {
    obsidian: {
      name: "Obsidian Glass",
      bg: "#090d16",
      surface: "rgba(17, 24, 39, 0.72)",
      border: "rgba(148, 163, 184, 0.16)",
      text: "#f1f5f9",
      muted: "#94a3b8",
      defaultAccent: "#38bdf8",
      secondary: "#818cf8",
      font: "'Inter', system-ui, -apple-system, sans-serif",
    },
    minimal: {
      name: "Editorial Minimal",
      bg: "#fafaf9",
      surface: "#ffffff",
      border: "#e7e5e4",
      text: "#1c1917",
      muted: "#57534e",
      defaultAccent: "#0f766e",
      secondary: "#0284c7",
      font: "'Georgia', 'Times New Roman', serif",
    },
    terminal: {
      name: "Cyber Terminal",
      bg: "#050807",
      surface: "#0b120e",
      border: "rgba(34, 197, 94, 0.25)",
      text: "#dcfce7",
      muted: "#86efac",
      defaultAccent: "#22c55e",
      secondary: "#10b981",
      font: "'JetBrains Mono', 'Fira Code', monospace",
    },
    bento: {
      name: "Bento Studio",
      bg: "#0f1014",
      surface: "#181a20",
      border: "rgba(255, 255, 255, 0.09)",
      text: "#f8fafc",
      muted: "#a1a1aa",
      defaultAccent: "#f97316",
      secondary: "#ec4899",
      font: "'Plus Jakarta Sans', system-ui, sans-serif",
    },
    aurora: {
      name: "Aurora Gradient",
      bg: "#070514",
      surface: "rgba(24, 18, 48, 0.68)",
      border: "rgba(192, 132, 252, 0.22)",
      text: "#f5f3ff",
      muted: "#c4b5fd",
      defaultAccent: "#a855f7",
      secondary: "#2dd4bf",
      font: "'Inter', system-ui, -apple-system, sans-serif",
    },
  };

  const PRESETS = {
    fullstack: {
      name: "Alex Rivera",
      title: "Senior Full-Stack Engineer",
      tagline: "Architecting low-latency web platforms, developer tooling, and crisp product experiences.",
      location: "San Francisco, CA",
      availability: "Open to Staff Roles",
      about:
        "I build resilient distributed systems and intuitive frontend interfaces. Over the past 6 years, I have led platform migrations, scaled real-time APIs to millions of daily requests, and mentored high-velocity product teams.",
      skills: ["TypeScript", "Python", "React", "FastAPI", "PostgreSQL", "Docker", "Kubernetes"],
      theme: "obsidian",
      accent: "#38bdf8",
      contact: {
        email: "alex.rivera@example.com",
        github: "https://github.com/alexrivera",
        linkedin: "https://linkedin.com/in/alexrivera",
        website: "https://alexrivera.dev",
        twitter: "",
      },
      projects: [
        {
          name: "PulseDB",
          year: "2026",
          description: "Zero-config query profiler and live index advisor for PostgreSQL clusters.",
          tech: "Python, FastAPI, React, WebSockets",
          url: "https://pulsedb.example.com",
          repo: "https://github.com/alexrivera/pulsedb",
        },
        {
          name: "EdgeGate",
          year: "2025",
          description: "Programmable API gateway with sub-2ms rate limiting and JWT verification.",
          tech: "Rust, TypeScript, Redis",
          url: "https://edgegate.example.com",
          repo: "https://github.com/alexrivera/edgegate",
        },
      ],
      experience: [
        {
          role: "Staff Software Engineer",
          company: "CloudScale Labs",
          period: "2023 – Present",
          summary: "Led core API architecture and cut p99 latency by 48% across 14 microservices.",
        },
      ],
    },
    ai: {
      name: "Dr. Maya Chen",
      title: "AI Systems & ML Researcher",
      tagline: "Bridging multimodal foundation models with reliable, interpretable production pipelines.",
      location: "Seattle, WA",
      availability: "Available for Advisory",
      about:
        "ML researcher and systems engineer focused on evaluation harnesses, retrieval-augmented generation, and efficient inference. Published in NeurIPS and ICML workshops on structured reasoning.",
      skills: ["PyTorch", "CUDA", "Transformers", "vLLM", "Python", "JAX", "Evals"],
      theme: "aurora",
      accent: "#a855f7",
      contact: {
        email: "maya.chen@example.com",
        github: "https://github.com/mayachen-ai",
        linkedin: "https://linkedin.com/in/mayachen",
        website: "",
        twitter: "https://x.com/mayachen_ai",
      },
      projects: [
        {
          name: "EvalForge",
          year: "2026",
          description: "Deterministic benchmarking suite for multi-step tool-using agents.",
          tech: "Python, PyTorch, SQLite",
          url: "",
          repo: "https://github.com/mayachen-ai/evalforge",
        },
        {
          name: "SparseKV",
          year: "2025",
          description: "Memory-efficient KV-cache compression kernel reducing VRAM footprint by 3.2x.",
          tech: "CUDA, C++, Triton",
          url: "https://sparsekv.example.com",
          repo: "https://github.com/mayachen-ai/sparsekv",
        },
      ],
      experience: [
        {
          role: "Senior Research Engineer",
          company: "Vertex Frontier",
          period: "2022 – Present",
          summary: "Designed post-training evaluation pipelines and synthetic data curation.",
        },
      ],
    },
    designer: {
      name: "Jordan Vale",
      title: "Principal Product Designer",
      tagline: "Crafting calm, high-craft digital products where typography meets interaction.",
      location: "New York, NY",
      availability: "Booking Q2 Projects",
      about:
        "I partner with early-stage founders and design-forward teams to turn complex workflows into effortless software. Obsessed with design systems, micro-interactions, and accessible contrast.",
      skills: ["Figma", "Design Systems", "Prototyping", "CSS Grid", "Motion", "User Research"],
      theme: "minimal",
      accent: "#0f766e",
      contact: {
        email: "jordan@vale.studio",
        github: "",
        linkedin: "https://linkedin.com/in/jordanvale",
        website: "https://vale.studio",
        twitter: "",
      },
      projects: [
        {
          name: "Looma Design System",
          year: "2026",
          description: "Multi-brand token architecture and 65+ WCAG AA accessible components.",
          tech: "Figma, Tokens Studio, Storybook",
          url: "https://looma.example.com",
          repo: "",
        },
      ],
      experience: [
        {
          role: "Principal Designer",
          company: "Vale Studio",
          period: "2021 – Present",
          summary: "Shipped 12+ B2B SaaS products and design systems from 0 to 1.",
        },
      ],
    },
  };

  let state = loadState();
  let currentHtml = "";
  let backendOnline = false;
  let backendAiConfigured = false;
  let debounceTimer = null;

  function clone(obj) {
    return JSON.parse(JSON.stringify(obj));
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) {
        const parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object") return parsed;
      }
    } catch (_) {}
    return clone(PRESETS.fullstack);
  }

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (_) {}
  }

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function safeUrl(url) {
    const u = String(url || "").trim();
    if (!u) return "";
    if (/^(https?:\/\/|mailto:)/i.test(u)) return u;
    return `https://${u}`;
  }

  function renderStudioPortfolio(d) {
    const t = THEMES[d.theme] || THEMES.obsidian;
    const accent = /^#[0-9a-fA-F]{6}$/.test(d.accent || "") ? d.accent : t.defaultAccent;
    const name = esc(d.name || "Your Name");
    const title = esc(d.title || "Software Engineer");
    const tagline = esc(d.tagline || "");
    const location = esc(d.location || "");
    const availability = esc(d.availability || "");
    const about = esc(d.about || "").replace(/\n/g, "<br>");
    const skills = (Array.isArray(d.skills) ? d.skills : [])
      .map((s) => `<span class="skill-chip">${esc(s)}</span>`)
      .join("");

    const projects = (Array.isArray(d.projects) ? d.projects : [])
      .filter((p) => p && p.name && p.name.trim())
      .map((p) => {
        const tags = String(p.tech || "")
          .split(",")
          .map((s) => s.trim())
          .filter(Boolean)
          .map((tag) => `<span class="tech-tag">${esc(tag)}</span>`)
          .join("");
        const links = [];
        if (safeUrl(p.url)) {
          links.push(`<a class="proj-link" href="${esc(safeUrl(p.url))}" target="_blank" rel="noopener noreferrer">Live Demo &rarr;</a>`);
        }
        if (safeUrl(p.repo)) {
          links.push(`<a class="proj-link" href="${esc(safeUrl(p.repo))}" target="_blank" rel="noopener noreferrer">Source Code &rarr;</a>`);
        }
        const yr = p.year ? `<span class="proj-year">${esc(p.year)}</span>` : "";
        return `
        <article class="card project-card reveal">
          <div class="card-top"><h3>${esc(p.name)}</h3>${yr}</div>
          <p class="card-desc">${esc(p.description || "")}</p>
          <div class="tech-row">${tags}</div>
          <div class="proj-links">${links.join("")}</div>
        </article>`;
      })
      .join("");

    const expItems = (Array.isArray(d.experience) ? d.experience : [])
      .filter((e) => e && (e.role || e.company))
      .map(
        (e) => `
      <div class="timeline-item reveal">
        <div class="timeline-meta"><strong>${esc(e.role)}</strong> <span class="muted">${esc(e.company)}</span></div>
        <span class="period">${esc(e.period || "")}</span>
        <p>${esc(e.summary || "")}</p>
      </div>`
      )
      .join("");

    const expSection = expItems
      ? `<section id="experience" class="section"><h2 class="section-title">Experience</h2><div class="timeline">${expItems}</div></section>`
      : "";

    const c = d.contact || {};
    const contactBtns = [];
    if (c.email) contactBtns.push(`<a class="btn btn-primary" href="mailto:${esc(c.email)}">Email Me</a>`);
    if (safeUrl(c.github)) contactBtns.push(`<a class="btn btn-ghost" href="${esc(safeUrl(c.github))}" target="_blank" rel="noopener noreferrer">GitHub</a>`);
    if (safeUrl(c.linkedin)) contactBtns.push(`<a class="btn btn-ghost" href="${esc(safeUrl(c.linkedin))}" target="_blank" rel="noopener noreferrer">LinkedIn</a>`);
    if (safeUrl(c.website)) contactBtns.push(`<a class="btn btn-ghost" href="${esc(safeUrl(c.website))}" target="_blank" rel="noopener noreferrer">Website</a>`);
    if (safeUrl(c.twitter)) contactBtns.push(`<a class="btn btn-ghost" href="${esc(safeUrl(c.twitter))}" target="_blank" rel="noopener noreferrer">X / Twitter</a>`);

    return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>${name} &mdash; ${title}</title>
<style>
  :root {
    --bg: ${t.bg};
    --surface: ${t.surface};
    --border: ${t.border};
    --text: ${t.text};
    --muted: ${t.muted};
    --accent: ${accent};
    --secondary: ${t.secondary};
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: ${t.font}; background: var(--bg); color: var(--text); line-height: 1.65; overflow-x: hidden; }
  .glow { position: fixed; inset: -20% auto auto 50%; width: 720px; height: 720px; transform: translateX(-50%); background: radial-gradient(circle, color-mix(in srgb, var(--accent) 22%, transparent), transparent 68%); pointer-events: none; z-index: 0; }
  .wrap { position: relative; z-index: 1; max-width: 1040px; margin: 0 auto; padding: 0 24px; }
  nav { position: sticky; top: 0; z-index: 50; backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); background: color-mix(in srgb, var(--bg) 82%, transparent); border-bottom: 1px solid var(--border); }
  .nav-inner { max-width: 1040px; margin: 0 auto; padding: 16px 24px; display: flex; justify-content: space-between; align-items: center; gap: 16px; }
  .brand { font-weight: 700; letter-spacing: -0.02em; color: var(--text); text-decoration: none; }
  .nav-links { display: flex; gap: 22px; flex-wrap: wrap; }
  .nav-links a { color: var(--muted); text-decoration: none; font-size: 0.92rem; transition: color 0.2s; }
  .nav-links a:hover { color: var(--accent); }
  .hero { padding: 84px 0 60px; }
  .meta-row { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; margin-bottom: 18px; }
  .badge { display: inline-flex; align-items: center; gap: 8px; padding: 6px 14px; border-radius: 999px; background: color-mix(in srgb, var(--accent) 14%, transparent); border: 1px solid color-mix(in srgb, var(--accent) 35%, transparent); color: var(--accent); font-size: 0.85rem; font-weight: 600; }
  .dot { width: 8px; height: 8px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 10px var(--accent); }
  .loc { color: var(--muted); font-size: 0.9rem; }
  h1 { font-size: clamp(2.3rem, 5.5vw, 4.1rem); line-height: 1.08; letter-spacing: -0.03em; margin-bottom: 12px; }
  .role { font-size: clamp(1.1rem, 2.5vw, 1.5rem); background: linear-gradient(120deg, var(--accent), var(--secondary)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 700; margin-bottom: 16px; }
  .tagline { max-width: 680px; color: var(--muted); font-size: 1.1rem; margin-bottom: 28px; }
  .cta-row { display: flex; gap: 12px; flex-wrap: wrap; }
  .btn { display: inline-flex; align-items: center; justify-content: center; padding: 11px 22px; border-radius: 10px; font-weight: 600; font-size: 0.95rem; text-decoration: none; transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s; }
  .btn-primary { background: var(--accent); color: #090d16; }
  .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 10px 26px color-mix(in srgb, var(--accent) 35%, transparent); }
  .btn-ghost { background: var(--surface); color: var(--text); border: 1px solid var(--border); }
  .btn-ghost:hover { border-color: var(--accent); transform: translateY(-2px); }
  .section { padding: 48px 0; border-top: 1px solid var(--border); }
  .section-title { font-size: 1.45rem; margin-bottom: 22px; letter-spacing: -0.02em; }
  .about-text { max-width: 760px; color: var(--muted); font-size: 1.04rem; }
  .skills-grid { display: flex; flex-wrap: wrap; gap: 10px; }
  .skill-chip { padding: 8px 14px; border-radius: 999px; background: var(--surface); border: 1px solid var(--border); font-size: 0.9rem; font-weight: 500; }
  .projects-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(270px, 1fr)); gap: 20px; }
  .card { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 24px; transition: transform 0.25s, border-color 0.25s; }
  .card:hover { transform: translateY(-4px); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }
  .card-top { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; margin-bottom: 10px; }
  .proj-year { font-size: 0.82rem; color: var(--muted); }
  .card-desc { color: var(--muted); font-size: 0.95rem; margin-bottom: 16px; }
  .tech-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }
  .tech-tag { font-size: 0.78rem; padding: 4px 10px; border-radius: 6px; background: color-mix(in srgb, var(--accent) 12%, transparent); color: var(--accent); font-weight: 600; }
  .proj-links { display: flex; gap: 16px; flex-wrap: wrap; }
  .proj-link { color: var(--text); font-size: 0.88rem; font-weight: 600; text-decoration: none; }
  .proj-link:hover { color: var(--accent); }
  .timeline { display: grid; gap: 16px; }
  .timeline-item { padding: 20px; border-radius: 14px; background: var(--surface); border: 1px solid var(--border); }
  .timeline-meta { display: flex; gap: 10px; flex-wrap: wrap; align-items: baseline; }
  .period { display: inline-block; margin: 4px 0 8px; font-size: 0.84rem; color: var(--accent); }
  .muted { color: var(--muted); }
  footer { padding: 38px 0 54px; border-top: 1px solid var(--border); color: var(--muted); font-size: 0.9rem; text-align: center; }
  .reveal { opacity: 0; transform: translateY(14px); transition: opacity 0.55s ease, transform 0.55s ease; }
  .reveal.visible { opacity: 1; transform: none; }
</style>
</head>
<body>
  <div class="glow"></div>
  <nav><div class="nav-inner"><a class="brand" href="#top">${name}</a><div class="nav-links"><a href="#about">About</a><a href="#skills">Skills</a><a href="#projects">Projects</a><a href="#contact">Contact</a></div></div></nav>
  <main id="top" class="wrap">
    <section class="hero">
      <div class="meta-row">${availability ? `<span class="badge"><span class="dot"></span>${availability}</span>` : ""}${location ? `<span class="loc">${location}</span>` : ""}</div>
      <h1>${name}</h1>
      <div class="role">${title}</div>
      ${tagline ? `<p class="tagline">${tagline}</p>` : ""}
      <div class="cta-row"><a class="btn btn-primary" href="#projects">View Projects</a><a class="btn btn-ghost" href="#contact">Get in Touch</a></div>
    </section>
    <section id="about" class="section reveal"><h2 class="section-title">About</h2><p class="about-text">${about}</p></section>
    <section id="skills" class="section reveal"><h2 class="section-title">Skills &amp; Stack</h2><div class="skills-grid">${skills}</div></section>
    <section id="projects" class="section"><h2 class="section-title">Selected Projects</h2><div class="projects-grid">${projects || '<article class="card"><p class="muted">Add projects in the Studio Editor to feature them here.</p></article>'}</div></section>
    ${expSection}
    <section id="contact" class="section reveal"><h2 class="section-title">Let&rsquo;s Connect</h2><div class="cta-row">${contactBtns.join("") || '<span class="muted">Add contact links in the Studio Editor.</span>'}</div></section>
  </main>
  <footer>&copy; 2026 ${name}. Built with AI Portfolio Studio.</footer>
  <script>
    const observer = new IntersectionObserver((entries) => { entries.forEach((e) => { if (e.isIntersecting) e.target.classList.add('visible'); }); }, { threshold: 0.08 });
    document.querySelectorAll('.reveal').forEach((el) => observer.observe(el));
  </script>
</body>
</html>`;
  }

  function setStatus(text, tone = "") {
    const bar = document.getElementById("status-bar");
    if (!bar) return;
    bar.className = `status-bar ${tone}`.trim();
    const msg = bar.querySelector("[data-status-msg]");
    if (msg) msg.textContent = text;
  }

  function updatePreview(html) {
    currentHtml = html;
    const frame = document.getElementById("preview-iframe");
    const codeEl = document.getElementById("code-view");
    const sizeEl = document.getElementById("code-size");
    if (frame) frame.srcdoc = html;
    if (codeEl) codeEl.textContent = html;
    if (sizeEl) {
      const kb = (new Blob([html]).size / 1024).toFixed(1);
      sizeEl.textContent = `${html.split("\n").length} lines · ${kb} KB`;
    }
  }

  function scheduleLivePreview() {
    saveState();
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
      updatePreview(renderStudioPortfolio(state));
      setStatus("Live preview synced (Studio Engine).", "ok");
    }, 120);
  }

  function renderThemePicker() {
    const box = document.getElementById("theme-grid");
    if (!box) return;
    box.innerHTML = Object.entries(THEMES)
      .map(
        ([key, t]) => `
        <button type="button" class="theme-card ${state.theme === key ? "active" : ""}" data-theme="${key}">
          <span class="swatch" style="background:${t.defaultAccent}"></span>
          <span>${t.name}</span>
        </button>`
      )
      .join("");
    box.querySelectorAll("[data-theme]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.theme;
        state.theme = key;
        state.accent = THEMES[key].defaultAccent;
        const accentInput = document.getElementById("field-accent");
        if (accentInput) accentInput.value = state.accent;
        renderThemePicker();
        scheduleLivePreview();
      });
    });
  }

  function renderSkills() {
    const box = document.getElementById("skills-chips");
    if (!box) return;
    box.innerHTML = (state.skills || [])
      .map(
        (s, idx) =>
          `<span class="chip">${esc(s)}<button type="button" aria-label="Remove ${esc(s)}" data-skill-del="${idx}">&times;</button></span>`
      )
      .join("");
    box.querySelectorAll("[data-skill-del]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.skills.splice(Number(btn.dataset.skillDel), 1);
        renderSkills();
        scheduleLivePreview();
      });
    });
  }

  function renderProjects() {
    const box = document.getElementById("projects-list");
    if (!box) return;
    box.innerHTML = (state.projects || [])
      .map(
        (p, idx) => `
      <div class="item-card" data-proj-idx="${idx}">
        <div class="item-card-head">
          <span>Project ${idx + 1}</span>
          <div class="item-actions">
            <button type="button" class="btn btn-sm" data-proj-up="${idx}" ${idx === 0 ? "disabled" : ""}>&uarr;</button>
            <button type="button" class="btn btn-sm" data-proj-down="${idx}" ${idx === state.projects.length - 1 ? "disabled" : ""}>&darr;</button>
            <button type="button" class="btn btn-sm btn-danger" data-proj-del="${idx}">Remove</button>
          </div>
        </div>
        <div class="form-grid">
          <div class="form-group"><label>Name</label><input type="text" data-proj-field="name" data-idx="${idx}" value="${esc(p.name || "")}"></div>
          <div class="form-group"><label>Year</label><input type="text" data-proj-field="year" data-idx="${idx}" value="${esc(p.year || "")}" placeholder="2026"></div>
        </div>
        <div class="form-group"><label>Description</label><textarea data-proj-field="description" data-idx="${idx}">${esc(p.description || "")}</textarea></div>
        <div class="form-group"><label>Tech Stack (comma-separated)</label><input type="text" data-proj-field="tech" data-idx="${idx}" value="${esc(p.tech || "")}"></div>
        <div class="form-grid">
          <div class="form-group"><label>Live URL</label><input type="url" data-proj-field="url" data-idx="${idx}" value="${esc(p.url || "")}" placeholder="https://..."></div>
          <div class="form-group"><label>Repo URL</label><input type="url" data-proj-field="repo" data-idx="${idx}" value="${esc(p.repo || "")}" placeholder="https://github.com/..."></div>
        </div>
      </div>`
      )
      .join("");

    box.querySelectorAll("[data-proj-field]").forEach((el) => {
      el.addEventListener("input", () => {
        const i = Number(el.dataset.idx);
        state.projects[i][el.dataset.projField] = el.value;
        scheduleLivePreview();
      });
    });
    box.querySelectorAll("[data-proj-del]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.projects.splice(Number(btn.dataset.projDel), 1);
        renderProjects();
        scheduleLivePreview();
      });
    });
    box.querySelectorAll("[data-proj-up]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const i = Number(btn.dataset.projUp);
        if (i > 0) {
          [state.projects[i - 1], state.projects[i]] = [state.projects[i], state.projects[i - 1]];
          renderProjects();
          scheduleLivePreview();
        }
      });
    });
    box.querySelectorAll("[data-proj-down]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const i = Number(btn.dataset.projDown);
        if (i < state.projects.length - 1) {
          [state.projects[i + 1], state.projects[i]] = [state.projects[i], state.projects[i + 1]];
          renderProjects();
          scheduleLivePreview();
        }
      });
    });
  }

  function renderExperience() {
    const box = document.getElementById("experience-list");
    if (!box) return;
    box.innerHTML = (state.experience || [])
      .map(
        (exp, idx) => `
      <div class="item-card">
        <div class="item-card-head">
          <span>Role ${idx + 1}</span>
          <button type="button" class="btn btn-sm btn-danger" data-exp-del="${idx}">Remove</button>
        </div>
        <div class="form-grid">
          <div class="form-group"><label>Role</label><input type="text" data-exp-field="role" data-idx="${idx}" value="${esc(exp.role || "")}"></div>
          <div class="form-group"><label>Company</label><input type="text" data-exp-field="company" data-idx="${idx}" value="${esc(exp.company || "")}"></div>
        </div>
        <div class="form-group"><label>Period</label><input type="text" data-exp-field="period" data-idx="${idx}" value="${esc(exp.period || "")}" placeholder="2023 – Present"></div>
        <div class="form-group"><label>Highlights</label><textarea data-exp-field="summary" data-idx="${idx}">${esc(exp.summary || "")}</textarea></div>
      </div>`
      )
      .join("");

    box.querySelectorAll("[data-exp-field]").forEach((el) => {
      el.addEventListener("input", () => {
        const i = Number(el.dataset.idx);
        state.experience[i][el.dataset.expField] = el.value;
        scheduleLivePreview();
      });
    });
    box.querySelectorAll("[data-exp-del]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.experience.splice(Number(btn.dataset.expDel), 1);
        renderExperience();
        scheduleLivePreview();
      });
    });
  }

  function syncInputsFromState() {
    const map = {
      "field-name": state.name || "",
      "field-title": state.title || "",
      "field-tagline": state.tagline || "",
      "field-location": state.location || "",
      "field-availability": state.availability || "",
      "field-about": state.about || "",
      "field-accent": state.accent || "#38bdf8",
      "field-email": state.contact?.email || "",
      "field-github": state.contact?.github || "",
      "field-linkedin": state.contact?.linkedin || "",
      "field-website": state.contact?.website || "",
      "field-twitter": state.contact?.twitter || "",
    };
    Object.entries(map).forEach(([id, val]) => {
      const el = document.getElementById(id);
      if (el) el.value = val;
    });
    const aboutCount = document.getElementById("about-count");
    if (aboutCount) aboutCount.textContent = `${(state.about || "").length} chars`;
    renderThemePicker();
    renderSkills();
    renderProjects();
    renderExperience();
  }

  async function detectBackend() {
    const pill = document.getElementById("mode-pill");
    try {
      const res = await fetch("/health", { method: "GET" });
      if (res.ok) {
        const data = await res.json();
        backendOnline = true;
        backendAiConfigured = Boolean(data.ai_configured);
        if (pill) {
          pill.className = backendAiConfigured ? "pill ai" : "pill";
          pill.innerHTML = `<span class="dot"></span>${backendAiConfigured ? `Gemini AI Ready (${esc(data.model)})` : "Backend Studio Mode"}`;
        }
        return;
      }
    } catch (_) {}
    if (pill) {
      pill.className = "pill";
      pill.innerHTML = `<span class="dot"></span>Static Studio Mode (Offline Ready)`;
    }
  }

  async function runAiGenerate() {
    const btn = document.getElementById("btn-ai-generate");
    if (btn) {
      btn.disabled = true;
      btn.textContent = "Generating...";
    }
    setStatus("Generating enhanced portfolio...", "");

    try {
      if (backendOnline) {
        const res = await fetch("/api/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ ...state, use_ai: true }),
        });
        const data = await res.json();
        if (res.ok && data.html_code) {
          updatePreview(data.html_code);
          if (data.mode === "ai") {
            setStatus("Generated with Gemini AI!", "ok");
          } else {
            setStatus(data.warning || "Generated with Studio Engine.", "warn");
          }
          return;
        }
      }

      const clientKey = sessionStorage.getItem(GEMINI_KEY_STORAGE) || "";
      if (clientKey) {
        const prompt = `Create a stunning, responsive, single-file HTML portfolio website for ${state.name} (${state.title}). Tagline: ${state.tagline}. About: ${state.about}. Skills: ${(state.skills || []).join(", ")}. Projects: ${JSON.stringify(state.projects || [])}. Contact: ${JSON.stringify(state.contact || {})}. Theme: ${state.theme} with accent ${state.accent}. Return ONLY valid JSON: {"info": null, "code": "<!DOCTYPE html>..."}`;
        const gRes = await fetch(
          `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${encodeURIComponent(clientKey)}`,
          {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              contents: [{ parts: [{ text: prompt }] }],
              generationConfig: { responseMimeType: "application/json" },
            }),
          }
        );
        if (gRes.ok) {
          const gData = await gRes.json();
          const raw = gData?.candidates?.[0]?.content?.parts?.[0]?.text || "";
          const parsed = JSON.parse(raw);
          if (parsed?.code) {
            updatePreview(parsed.code);
            setStatus("Generated directly with your Gemini API key!", "ok");
            return;
          }
        }
      }

      updatePreview(renderStudioPortfolio(state));
      setStatus("Generated locally with Studio Engine (set Gemini key for AI copywriting).", "ok");
    } catch (err) {
      updatePreview(renderStudioPortfolio(state));
      setStatus(`Used Studio Engine fallback (${err.message}).`, "warn");
    } finally {
      if (btn) {
        btn.disabled = false;
        btn.textContent = "AI Enhance & Build";
      }
    }
  }

  function initStudio() {
    if (!document.getElementById("studio-app")) return;

    const fieldBindings = [
      ["field-name", (v) => (state.name = v)],
      ["field-title", (v) => (state.title = v)],
      ["field-tagline", (v) => (state.tagline = v)],
      ["field-location", (v) => (state.location = v)],
      ["field-availability", (v) => (state.availability = v)],
      [
        "field-about",
        (v) => {
          state.about = v;
          const c = document.getElementById("about-count");
          if (c) c.textContent = `${v.length} chars`;
        },
      ],
      ["field-accent", (v) => (state.accent = v)],
      ["field-email", (v) => ((state.contact = state.contact || {}).email = v)],
      ["field-github", (v) => ((state.contact = state.contact || {}).github = v)],
      ["field-linkedin", (v) => ((state.contact = state.contact || {}).linkedin = v)],
      ["field-website", (v) => ((state.contact = state.contact || {}).website = v)],
      ["field-twitter", (v) => ((state.contact = state.contact || {}).twitter = v)],
    ];

    fieldBindings.forEach(([id, setter]) => {
      const el = document.getElementById(id);
      if (el) {
        el.addEventListener("input", () => {
          setter(el.value);
          scheduleLivePreview();
        });
      }
    });

    const skillInput = document.getElementById("skill-input");
    if (skillInput) {
      skillInput.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === ",") {
          e.preventDefault();
          const val = skillInput.value.replace(/,/g, "").trim();
          if (val && !(state.skills || []).includes(val)) {
            state.skills = state.skills || [];
            state.skills.push(val);
            skillInput.value = "";
            renderSkills();
            scheduleLivePreview();
          }
        }
      });
    }

    document.getElementById("add-project-btn")?.addEventListener("click", () => {
      state.projects = state.projects || [];
      state.projects.push({ name: "", year: "2026", description: "", tech: "", url: "", repo: "" });
      renderProjects();
      scheduleLivePreview();
    });

    document.getElementById("add-exp-btn")?.addEventListener("click", () => {
      state.experience = state.experience || [];
      state.experience.push({ role: "", company: "", period: "", summary: "" });
      renderExperience();
      scheduleLivePreview();
    });

    document.querySelectorAll("[data-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.preset;
        if (PRESETS[key]) {
          state = clone(PRESETS[key]);
          syncInputsFromState();
          scheduleLivePreview();
          setStatus(`Loaded "${PRESETS[key].name}" preset.`, "ok");
        }
      });
    });

    document.getElementById("btn-ai-generate")?.addEventListener("click", runAiGenerate);

    document.getElementById("btn-download")?.addEventListener("click", () => {
      const blob = new Blob([currentHtml], { type: "text/html;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `${(state.name || "portfolio").toLowerCase().replace(/[^a-z0-9]+/g, "-")}-portfolio.html`;
      a.click();
      URL.revokeObjectURL(url);
      setStatus("Downloaded standalone HTML portfolio!", "ok");
    });

    document.getElementById("btn-copy")?.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(currentHtml);
        setStatus("Copied HTML to clipboard!", "ok");
      } catch (_) {
        setStatus("Clipboard copy blocked; use Download HTML instead.", "warn");
      }
    });

    document.getElementById("btn-open-tab")?.addEventListener("click", () => {
      const blob = new Blob([currentHtml], { type: "text/html;charset=utf-8" });
      window.open(URL.createObjectURL(blob), "_blank", "noopener");
    });

    document.getElementById("btn-export-json")?.addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "portfolio-data.json";
      a.click();
      setStatus("Exported portfolio JSON.", "ok");
    });

    document.getElementById("import-json-input")?.addEventListener("change", (e) => {
      const file = e.target.files?.[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          const imported = JSON.parse(String(reader.result || "{}"));
          if (imported && typeof imported === "object") {
            state = imported;
            syncInputsFromState();
            scheduleLivePreview();
            setStatus("Imported portfolio JSON!", "ok");
          }
        } catch (_) {
          setStatus("Invalid JSON file.", "err");
        }
      };
      reader.readAsText(file);
    });

    document.getElementById("btn-reset")?.addEventListener("click", () => {
      state = clone(PRESETS.fullstack);
      syncInputsFromState();
      scheduleLivePreview();
      setStatus("Reset to default template.", "ok");
    });

    document.getElementById("btn-studio-theme")?.addEventListener("click", () => {
      document.body.classList.toggle("studio-light");
    });

    const geminiInput = document.getElementById("client-gemini-key");
    if (geminiInput) {
      geminiInput.value = sessionStorage.getItem(GEMINI_KEY_STORAGE) || "";
      geminiInput.addEventListener("input", () => {
        sessionStorage.setItem(GEMINI_KEY_STORAGE, geminiInput.value.trim());
      });
    }

    document.querySelectorAll("[data-viewport]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll("[data-viewport]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const frame = document.getElementById("preview-iframe");
        if (frame) {
          frame.className = `preview-frame ${btn.dataset.viewport === "desktop" ? "" : btn.dataset.viewport}`.trim();
        }
      });
    });

    document.querySelectorAll("[data-view-tab]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll("[data-view-tab]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const isCode = btn.dataset.viewTab === "code";
        const frame = document.getElementById("preview-iframe");
        const codeEl = document.getElementById("code-view");
        if (frame) frame.style.display = isCode ? "none" : "block";
        if (codeEl) codeEl.style.display = isCode ? "block" : "none";
      });
    });

    syncInputsFromState();
    updatePreview(renderStudioPortfolio(state));
    detectBackend();
  }

  document.addEventListener("DOMContentLoaded", initStudio);
})();
