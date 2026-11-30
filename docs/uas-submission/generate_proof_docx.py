"""Generate Finishline UAS Proof Document (.docx) with labeled sections A1–E3.

Usage:
    python3 docs/uas-submission/generate_proof_docx.py
"""
from pathlib import Path
from docx import Document
from docx.shared import Inches

ROOT = Path(__file__).resolve().parent
SCREENSHOTS_DIR = ROOT / "screenshots"
OUTPUT_PATH = ROOT / "Finishline_UAS_Proof_A1_E3.docx"

ITEMS = [
    ("A1", "Web, Mobile & API Integration", "A1_web_and_mobile_same_api.png",
     "Web (React + Vite) and Mobile (Expo Go) both connected to the live Railway backend."),
    ("A2", "CRUD with SQLite / libsql", "A2_crud_sqlite.png",
     "Create, Read, Update, Delete operations persisted in SQLite/libsql with form and server validation."),
    ("A3", "Main Flow Stability", "A3_error_and_empty_states.png",
     "Graceful loading, empty, 401 session-expired, and network retry states without crashes."),
    ("B1", "React / Component Structure", "B1_component_structure.png",
     "Modular components, shared hooks/contexts, and clean separation across web and mobile."),
    ("B2", "API & Backend Design", "B2_api_design.png",
     "RESTful endpoints with clear JSON payloads and 200/201/400/401/403/404/503 status codes."),
    ("B3", "Code Style & Readability", "B3_code_style_lint.png",
     "Clean formatting, oxlint 0 errors, and clear comments on non-obvious logic."),
    ("C1", "API Backend (Express + SQLite)", "C1_railway_backend_live.png",
     "Live Railway deployment (/api/health -> 200 OK) serving real database records."),
    ("C2", "User Auth (JWT)", "C2_jwt_auth_isolation.png",
     "JWT login, encrypted SecureStore token on mobile, and server-side user data isolation."),
    ("C3", "AI Feature (Fit Advisor)", "C3_ai_fit_advisor.png",
     "Server-side OpenRouter integration with deterministic fallback and AI-generated labeling."),
    ("D1", "Deployed & Live", "D1_deployed_dashboards.png",
     "Railway environment variable names (values hidden), GitHub Pages URL, and Expo Go on phone."),
    ("D2", "Git History", "D2_git_commit_history.png",
     "Team commit history across contributors on GitHub."),
    ("E1", "5-Minute Live Demo", "E1_live_demo_ready.png",
     "Live demonstration setup with Web App and Expo Go Mobile App sharing Railway."),
    ("E2", "Architecture Diagram", "E2_architecture_diagram.png",
     "System architecture diagram showing Web, Mobile, Express API, SQLite/libsql, and OpenRouter."),
    ("E3", "Q&A Readiness", "E3_qa_preparation.png",
     "Team Q&A preparation and per-member code ownership."),
]


def main():
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    doc = Document()
    doc.add_heading("Finishline — UAS Rubric Proof (A1 – E3)", level=0)
    doc.add_paragraph(
        "Group 14: Muhammad Yunus Zulfikar Putra Dwi Hakim, Yemima Nathania Anaya, "
        "Calvin Japutra, Norman Abimael Zachary"
    )

    for code, title, filename, caption in ITEMS:
        doc.add_heading(f"{code} — {title}", level=1)
        doc.add_paragraph(caption)
        img_path = SCREENSHOTS_DIR / filename
        if img_path.exists():
            doc.add_picture(str(img_path), width=Inches(6.0))
        else:
            doc.add_paragraph(f"[Placeholder: Add screenshot at {img_path.relative_to(ROOT.parent.parent)}]")

    doc.save(OUTPUT_PATH)
    print(f"Generated {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

