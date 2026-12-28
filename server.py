import html
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "index.html"

INTERNSHIP_DATA = {
    "title": "Summer 2027 Engineering Internship",
    "term": "Summer 2027",
    "location": "Mason City, IA",
    "apply_url": "https://example.com/apply-mason-city-engineering-internship",
    "summary": (
        "Hands-on civil engineering and land surveying internship in Mason City, IA, "
        "combining field inspections, elevation and infrastructure work, quality "
        "assurance, and permit preparation."
    ),
    "qualifications": [
        {
            "id": "hs-ged",
            "label": "High school degree or accredited GED",
            "detail": "Required foundational credential.",
        },
        {
            "id": "enrollment",
            "label": (
                "Current enrollment in a four-year university or technical certification "
                "program with an emphasis in Civil Engineering or Land Surveying"
            ),
            "detail": "Active coursework in civil engineering, land surveying, or a closely related technical track.",
        },
    ],
    "duties": [
        {
            "title": "Traffic Sign Inventory",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Cataloging signage locations, condition, and visibility out in the field.",
        },
        {
            "title": "Locate underground infrastructure",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Helping identify and verify subsurface utility locations before work proceeds.",
        },
        {
            "title": "Inspect utility installations",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Checking utility installation work against project plans and standards.",
        },
        {
            "title": "Set sidewalk elevations with level and rod",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Taking optical/survey level and rod readings to establish accurate sidewalk grades.",
        },
        {
            "title": "Observe construction projects for quality assurance",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Monitoring active site work and noting quality assurance observations.",
        },
        {
            "title": "Maintain engineering and infrastructure records",
            "category": "records",
            "category_label": "Records & Permits",
            "note": "Organizing accurate field notes, logs, and infrastructure records.",
        },
        {
            "title": "Perform office-related functions, such as preparing permits",
            "category": "records",
            "category_label": "Records & Permits",
            "note": "Supporting administrative and permitting workflows such as drafting or assembling permits.",
        },
    ],
    "perks": [
        "Practical field experience in Mason City, IA alongside experienced staff",
        "Balanced mix of outdoor site/surveying work and office record/permit tasks",
        "Real project accountability from day one",
        "Direct exposure to civil engineering and land surveying workflows",
    ],
    "timeline": [
        {
            "stage": "Applications Open",
            "window": "Early 2027",
            "status": "Open / Upcoming",
            "detail": "Submit your application with your current school and program details.",
        },
        {
            "stage": "Application Review & Screening",
            "window": "Spring 2027",
            "status": "Selection",
            "detail": "Applications are reviewed for Civil Engineering or Land Surveying program fit and availability.",
        },
        {
            "stage": "Interviews & Offers",
            "window": "Spring 2027",
            "status": "Final Steps",
            "detail": "Selected candidates complete interviews and receive offer details.",
        },
        {
            "stage": "Internship Kickoff",
            "window": "Summer 2027",
            "status": "Start in Mason City, IA",
            "detail": "Begin field inspections, surveying/elevation work, records, and permit tasks.",
        },
    ],
}


def build_page_html() -> str:
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    # Escape </script> inside JSON so inline script tags never break early
    safe_json = json.dumps(INTERNSHIP_DATA).replace("</", "<\\/")

    replacements = {
        "{{TITLE}}": html.escape(INTERNSHIP_DATA["title"]),
        "{{TERM}}": html.escape(INTERNSHIP_DATA["term"]),
        "{{LOCATION}}": html.escape(INTERNSHIP_DATA["location"]),
        "{{APPLY_URL}}": html.escape(INTERNSHIP_DATA["apply_url"], quote=True),
        "{{SUMMARY}}": html.escape(INTERNSHIP_DATA["summary"]),
        "{{JOB_DATA_JSON}}": safe_json,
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
