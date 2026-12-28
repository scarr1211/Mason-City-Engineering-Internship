import html
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "index.html"

INTERNSHIP_DATA = {
    "title": "Summer 2027 Engineering Internship",
    "cohort_size": "Fewer than 5 interns selected",
    "term": "Summer 2027 (10–12 weeks)",
    "location": "Mason City, IA",
    "apply_url": "https://example.com/apply-summer-2027-engineering",
    "summary": (
        "A small-cohort engineering internship in Mason City, IA where you ship real "
        "production features, pair closely with senior engineers, and own an end-to-end "
        "project from design to launch."
    ),
    "required_qualifications": [
        "Currently pursuing a Bachelor's or Master's degree in Computer Science, Software Engineering, or a related technical field (graduating Dec 2027 or later)",
        "Strong fundamentals in data structures, debugging, and writing clean code in at least one language (such as Python, TypeScript, Go, or C++)",
        "Familiarity with Git workflows, pull requests, and basic automated testing",
        "Clear written and verbal communication with ability to work independently on scoped tasks",
    ],
    "preferred_qualifications": [
        "Experience building and deploying web services, APIs, or data pipelines",
        "Prior side projects, open-source contributions, or coursework involving databases or cloud hosting",
        "Comfort reading system logs, profiling performance, and writing clear technical notes",
    ],
    "responsibilities": [
        "Build and ship scoped product or platform features alongside an engineering mentor",
        "Write unit and integration tests and participate in constructive code reviews",
        "Investigate bugs, measure system behavior, and document architectural decisions",
        "Present a short end-of-summer demo of your core project to the team",
    ],
    "perks": [
        "1-on-1 weekly mentorship and direct code-review feedback",
        "Small cohort (fewer than 5 interns) so your work has high visibility",
        "Competitive hourly compensation (update rate or stipend details)",
        "Flexible core hours and stipend/equipment support (update as applicable)",
    ],
    "timeline": [
        ("Applications Open", "January 2027", "Upcoming"),
        ("Application Deadline", "March 15, 2027", "Key Date"),
        ("Technical & Team Interviews", "Late March – April 2027", "Selection"),
        ("Offers & Onboarding", "April 2027", "Final"),
        ("Internship Starts", "June 2027", "Cohort Kickoff"),
    ],
}


def render_list_items(items: list[str]) -> str:
    return "".join(f"<li>{html.escape(item)}</li>" for item in items)


def render_timeline(steps: list[tuple[str, str, str]]) -> str:
    rows = []
    for stage, window, status in steps:
        rows.append(
            '<div class="timeline-row">'
            f'<div><div class="stage-title">{html.escape(stage)}</div>'
            f'<div class="stage-meta">{html.escape(status)}</div></div>'
            f'<div class="stage-meta">{html.escape(window)}</div>'
            "</div>"
        )
    return "".join(rows)


def build_page_html() -> str:
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    replacements = {
        "{{TITLE}}": html.escape(INTERNSHIP_DATA["title"]),
        "{{COHORT_SIZE}}": html.escape(INTERNSHIP_DATA["cohort_size"]),
        "{{TERM}}": html.escape(INTERNSHIP_DATA["term"]),
        "{{LOCATION}}": html.escape(INTERNSHIP_DATA["location"]),
        "{{APPLY_URL}}": html.escape(INTERNSHIP_DATA["apply_url"], quote=True),
        "{{SUMMARY}}": html.escape(INTERNSHIP_DATA["summary"]),
        "{{REQUIRED_QUALIFICATIONS_HTML}}": render_list_items(
            INTERNSHIP_DATA["required_qualifications"]
        ),
        "{{PREFERRED_QUALIFICATIONS_HTML}}": render_list_items(
            INTERNSHIP_DATA["preferred_qualifications"]
        ),
        "{{RESPONSIBILITIES_HTML}}": render_list_items(
            INTERNSHIP_DATA["responsibilities"]
        ),
        "{{PERKS_HTML}}": render_list_items(INTERNSHIP_DATA["perks"]),
        "{{TIMELINE_HTML}}": render_timeline(INTERNSHIP_DATA["timeline"]),
    }
    rendered = template
    for placeholder, value in replacements.items():
        rendered = rendered.replace(placeholder, value)
    return rendered


class InternshipHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Not found")
            return

        body = build_page_html().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(f"[server] {self.address_string()} - {format % args}")


def main():
    port = int(os.environ.get("PORT", 8000))
    server = ThreadingHTTPServer(("0.0.0.0", port), InternshipHandler)
    print(f"Serving internship dashboard on http://0.0.0.0:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
