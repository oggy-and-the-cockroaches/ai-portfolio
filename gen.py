from __future__ import annotations

from pathlib import Path

from portfolio_engine import generate_portfolio


def ask_question(prompt: str, multi_line: bool = False) -> str:
    """Prompt the user for CLI input."""
    print(f"\n{prompt}")
    if multi_line:
        print("(Enter a blank line when you're finished)")
        lines = []
        while True:
            line = input("> ")
            if not line:
                break
            lines.append(line)
        return "\n".join(lines)
    return input("> ")


def collect_user_info() -> dict:
    """Guide the user through an interactive CLI form to collect portfolio details."""
    print("--- AI Portfolio Studio CLI ---")
    print("Provide your details to generate a single-file portfolio website.")

    details = {
        "name": ask_question("Full name:"),
        "title": ask_question("Profession / Title (e.g., Software Engineer):"),
        "tagline": ask_question("Short tagline (optional):"),
        "about": ask_question("About you:", multi_line=True),
        "skills": ask_question("Key skills, comma-separated (e.g., Python, React, SQL):"),
        "theme": ask_question("Theme (obsidian, minimal, terminal, bento, aurora) [obsidian]:")
        or "obsidian",
        "projects": [],
        "contact": {
            "email": ask_question("Email address:"),
            "linkedin": ask_question("LinkedIn URL (optional):"),
            "github": ask_question("GitHub URL (optional):"),
        },
    }

    while True:
        add_project = ask_question("\nAdd a project? (yes/no)").strip().lower()
        if add_project not in ("yes", "y"):
            break
        details["projects"].append(
            {
                "name": ask_question("Project name:"),
                "description": ask_question("Project description:", multi_line=True),
                "tech": ask_question("Technologies used (comma-separated):"),
                "url": ask_question("Live demo URL (optional):"),
                "repo": ask_question("Source repo URL (optional):"),
            }
        )

    return details


def main() -> None:
    user_details = collect_user_info()
    print("\nGenerating your portfolio...")
    result = generate_portfolio(user_details, use_ai=True)

    output_path = Path("portfolio.html")
    output_path.write_text(result["html_code"], encoding="utf-8")

    mode_label = "Gemini AI" if result.get("mode") == "ai" else "Studio Engine"
    print(f"\nSuccess ({mode_label})! Saved to {output_path.resolve()}")
    if result.get("warning"):
        print(f"Note: {result['warning']}")


if __name__ == "__main__":
    main()
