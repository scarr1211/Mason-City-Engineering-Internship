import html
import json
import os
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from mimetypes import guess_type
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "index.html"
STATIC_DIR = BASE_DIR / "static"

INTERNSHIP_DATA = {
    "title": "Summer 2027 Engineering Intern",
    "department": "Engineering Department",
    "department_url": "https://www.masoncity.net/17955/engineering",
    "organization": "City of Mason City, IA",
    "term": "Summer 2027",
    "location": "Mason City, IA",
    "schedule": "Mon–Fri, 8:00 AM–4:30 PM",
    "apply_url": "https://example.com/apply-mason-city-engineering-internship",
    "mission": (
        "Provide public infrastructure essential to the safety, health, mobility, and "
        "quality of life for citizens, businesses, and visitors in Mason City."
    ),
    "summary": (
        "Gain hands-on municipal civil engineering experience across environmental "
        "regulations, water, sewer, traffic, streets, and public works projects."
    ),
    "logistics": [
        {
            "label": "Work Hours",
            "value": "Mon–Fri, 8:00 AM–4:30 PM",
            "detail": "Regular attendance required; start and end dates can adjust to your college schedule.",
        },
        {
            "label": "Travel & Time Off",
            "value": "No overnight travel",
            "detail": "Unpaid vacation days are negotiable; arrange reliable transportation to work sites.",
        },
        {
            "label": "License Requirement",
            "value": "Valid driver's license",
            "detail": "Must hold a valid driver's license or obtain one before employment starts.",
        },
        {
            "label": "Infrastructure Focus",
            "value": "Water, Sewer, Traffic & Streets",
            "detail": "Includes environmental regulations, civil engineering technology, and public works.",
        },
    ],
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
        {
            "id": "drivers-license",
            "label": "Valid driver's license (or ability to obtain prior to hire)",
            "detail": "Required for site visits and municipal travel in Mason City.",
        },
    ],
    "skills": [
        "Proficiency in math and accurate, efficient task execution",
        "Ability to follow oral and written directions and see tasks through to completion",
        "Strong working relationships with staff, supervisors, contractors, agencies, and the public",
        "Aptitude to learn municipal engineering principles, regulations, and policies",
        "Basic surveying, flagging, data collection, or tool skills helpful (not required)",
    ],
    "duties": [
        {
            "title": "Update Traffic Sign Inventory & counts",
            "category": "field",
            "category_label": "Field & Site",
            "note": (
                "Take photos, attach/remove ID tags, log attributes and GPS locations, "
                "inventory stock, flag replacements, and run traffic counts."
            ),
        },
        {
            "title": "Respond to Iowa One-Call locates",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Mark underground infrastructure and share locate records with contractors before excavation.",
        },
        {
            "title": "Inspect sewer & water service lines",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Assist with sanitary sewer and water service line inspections to verify spec compliance.",
        },
        {
            "title": "Set sidewalk grade elevations",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Use a level and rod to help set elevations for sidewalk grades.",
        },
        {
            "title": "Observe construction quality assurance",
            "category": "field",
            "category_label": "Field & Site",
            "note": "Monitor project work for material quality and construction method compliance.",
        },
        {
            "title": "Maintain engineering records",
            "category": "records",
            "category_label": "Records & Office",
            "note": "Keep written and electronic engineering and infrastructure records organized and current.",
        },
        {
            "title": "Support office, permits & mapping tasks",
            "category": "records",
            "category_label": "Records & Office",
            "note": (
                "Prepare permits, correspondence, and maps; reduce field notes; copy/print "
                "materials; answer phones; and follow all safety rules."
            ),
        },
    ],
    "perks": [
        "Practical municipal engineering experience in Mason City, IA",
        "Balanced mix of outdoor field work and office, records, and permit tasks",
        "Flexible college start/end dates and negotiable unpaid vacation days",
        "No overnight travel required with direct public works exposure",
    ],
    "timeline": [
        {
            "stage": "Applications Open",
            "window": "Early 2027",
            "status": "Open / Upcoming",
            "detail": "Submit your application along with your availability and college schedule.",
        },
        {
            "stage": "Application Review & Screening",
            "window": "Spring 2027",
            "status": "Selection",
            "detail": "Reviewed for Civil Engineering or Land Surveying fit, math/communication skills, and license status.",
        },
        {
            "stage": "Interviews & Offers",
            "window": "Spring 2027",
            "status": "Final Steps",
            "detail": "Selected candidates interview and finalize start/end dates and any unpaid time off.",
        },
        {
            "stage": "Internship Kickoff",
            "window": "Summer 2027",
            "status": "Mason City, IA",
            "detail": "Begin Mon–Fri (8:00 AM–4:30 PM) field inspections, locates, surveying, and records work.",
        },
    ],
}


def get_logo_url() -> str:
    env_name = os.environ.get("LOGO_FILENAME", "").strip()
    if env_name:
        return f"/static/{Path(env_name).name}"

    if STATIC_DIR.is_dir():
        for ext in (".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"):
            candidate = STATIC_DIR / f"Picture1{ext}"
            if candidate.is_file():
                return f"/static/{candidate.name}"
        for file in sorted(STATIC_DIR.iterdir()):
            if file.is_file() and not file.name.startswith("."):
                return f"/static/{file.name}"

    return "/static/Picture1.jpg"


@lru_cache(maxsize=1)
def _read_template_cached(mtime_ns: int) -> str:
    return TEMPLATE_PATH.read_text(encoding="utf-8")


def load_template() -> str:
    mtime_ns = TEMPLATE_PATH.stat().st_mtime_ns
    if os.environ.get("RELOAD_TEMPLATE", "").strip() in ("1", "true", "yes"):
        return TEMPLATE_PATH.read_text(encoding="utf-8")
    return _read_template_cached(mtime_ns)


def serialize_job_data(data: dict) -> str:
    return (
        json.dumps(data, ensure_ascii=False)
        .replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def build_page_html() -> str:
    template = load_template()
    replacements = {
        "{{TITLE}}": html.escape(INTERNSHIP_DATA["title"]),
        "{{ORGANIZATION}}": html.escape(INTERNSHIP_DATA["organization"]),
        "{{DEPARTMENT}}": html.escape(INTERNSHIP_DATA["department"]),
        "{{DEPT_URL}}": html.escape(INTERNSHIP_DATA["department_url"], quote=True),
        "{{TERM}}": html.escape(INTERNSHIP_DATA["term"]),
        "{{LOCATION}}": html.escape(INTERNSHIP_DATA["location"]),
        "{{SCHEDULE}}": html.escape(INTERNSHIP_DATA["schedule"]),
        "{{APPLY_URL}}": html.escape(INTERNSHIP_DATA["apply_url"], quote=True),
        "{{MISSION}}": html.escape(INTERNSHIP_DATA["mission"]),
        "{{SUMMARY}}": html.escape(INTERNSHIP_DATA["summary"]),
        "{{LOGO_URL}}": html.escape(get_logo_url(), quote=True),
        "{{JOB_DATA_JSON}}": serialize_job_data(INTERNSHIP_DATA),
    }
    rendered = template
    for placeholder, value in replacements.items():
        rendered = rendered.replace(placeholder, value)
    return rendered


class InternshipHandler(BaseHTTPRequestHandler):
    def _send_common_headers(self, content_type: str, length: int) -> None:
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(length))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        self.send_header("Cache-Control", "no-store")

    def _serve_static(self, request_path: str) -> bool:
        if not request_path.startswith("/static/"):
            return False

        rel_path = request_path.removeprefix("/static/")
        static_root = STATIC_DIR.resolve()
        target = (static_root / rel_path).resolve()

        if static_root not in target.parents or not target.is_file():
            body = b"Not found"
            self.send_response(404)
            self._send_common_headers("text/plain; charset=utf-8", len(body))
            self.end_headers()
            self.wfile.write(body)
            return True

        content_type, _ = guess_type(str(target))
        body = target.read_bytes()
        self.send_response(200)
        self._send_common_headers(content_type or "application/octet-stream", len(body))
        self.end_headers()
        self.wfile.write(body)
        return True

    def do_GET(self) -> None:
        request_path = self.path.split("?", 1)[0]

        if self._serve_static(request_path):
            return

        if request_path not in ("/", "/index.html"):
            body = b"Not found"
            self.send_response(404)
            self._send_common_headers("text/plain; charset=utf-8", len(body))
            self.end_headers()
            self.wfile.write(body)
            return

        try:
            body = build_page_html().encode("utf-8")
        except OSError as exc:
            err_body = f"Template error: {exc}".encode("utf-8")
            self.send_response(500)
            self._send_common_headers("text/plain; charset=utf-8", len(err_body))
            self.end_headers()
            self.wfile.write(err_body)
            return

        self.send_response(200)
        self._send_common_headers("text/html; charset=utf-8", len(body))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:
        print(f"[server] {self.address_string()} - {format % args}")


def main() -> None:
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer((host, port), InternshipHandler)
    print(f"Serving internship dashboard on http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
