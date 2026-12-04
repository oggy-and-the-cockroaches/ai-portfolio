# AI Portfolio Studio

A dual-mode (static GitHub Pages + Python backend) portfolio builder with **live split-pane preview**, **5 curated themes**, **responsive viewport testing**, and **optional Gemini AI enhancement**.

## Features
- **Live Split-Pane Studio**: Edit identity, skills, projects, experience, and contact links with instant live preview.
- **5 Curated Themes**: *Obsidian Glass*, *Editorial Minimal*, *Cyber Terminal*, *Bento Studio*, and *Aurora Gradient*, plus custom accent colors.
- **Responsive Viewport Switcher**: Test Desktop, Tablet (`768px`), and Mobile (`375px`) layouts directly in the studio.
- **Offline-First Studio Engine + Gemini AI**: Works out-of-the-box without an API key, or connects to Google Gemini (`GEMINI_API`) for AI-crafted copy and layouts.
- **Zero-Lock-In Export**: Download a single self-contained `portfolio.html`, copy raw HTML, or export/import your portfolio data as JSON.

## Quick Start

### Option 1: Static / GitHub Pages
Open `index.html` directly or deploy the repository root to GitHub Pages. Everything runs client-side, with optional in-browser Gemini key support (`sessionStorage`).

### Option 2: Python Web Server
```bash
pip install -r requirements.txt
python app.py
```
Then open `http://127.0.0.1:5001`. (`app.py` uses Flask when installed and falls back cleanly to Python's stdlib HTTP server otherwise.)

### Option 3: Interactive CLI
```bash
python gen.py
```

## Running Tests
```bash
pytest -v
```
