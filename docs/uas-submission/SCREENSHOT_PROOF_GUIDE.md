# Screenshot Proof Guide (A1 – E3)

Save all screenshots in `docs/uas-submission/screenshots/` using the exact filenames below, then run:

```bash
python3 docs/uas-submission/generate_proof_docx.py
```

## Checklist of Required Screenshots

| Label | Filename | What to Capture |
|---|---|---|
| **A1** | `A1_web_and_mobile_same_api.png` | Side-by-side (or collage) of Web Dashboard + Expo Go Shop screen showing the exact same seeded shoes from Railway. |
| **A2** | `A2_crud_sqlite.png` | Admin creating/editing a shoe on Web (`#/add-shoe` or inline edit) + updated item appearing in Shop. |
| **A3** | `A3_error_and_empty_states.png` | Mobile/Web showing graceful loading, empty state, or network retry banner without crashing. |
| **B1** | `B1_component_structure.png` | VS Code explorer showing modular `src/components/`, `src/pages/`, and `mobile-app/components/`. |
| **B2** | `B2_api_design.png` | Terminal / Postman / Network tab showing `200`, `201`, `401`, `403`, `404` JSON responses from Railway. |
| **B3** | `B3_code_style_lint.png` | Terminal output of `npm run lint` (0 errors) and clean commented code in `backend/routes/orders.js`. |
| **C1** | `C1_railway_backend_live.png` | Browser showing `https://webmobileappdevteamprojectyunusjaputrayemima-production.up.railway.app/api/health` returning `{"status":"ok",...}`. |
| **C2** | `C2_jwt_auth_isolation.png` | Web/Mobile logged in as `client` showing only `client`'s orders (`GET /api/orders/mine`), plus `403` on admin route. |
| **C3** | `C3_ai_fit_advisor.png` | AI Fit Advisor modal/tab showing `AI-generated` or fallback picks for split foot sizes (e.g., L 9 / R 9.5). |
| **D1** | `D1_deployed_dashboards.png` | Railway Variables tab (variable **NAMES ONLY**, blur/hide all values!) + GitHub Pages live URL + Expo Go running on phone. |
| **D2** | `D2_git_commit_history.png` | GitHub Insights → Contributors / `git shortlog -sn` showing team members' commits. |
| **E1** | `E1_live_demo_ready.png` | Slide/screen of the 5-minute demo setup (Web + Expo Go side-by-side). |
| **E2** | `E2_architecture_diagram.png` | Rendered Mermaid diagram from `docs/uas-submission/ARCHITECTURE.md`. |
| **E3** | `E3_qa_preparation.png` | Team Q&A notes / `PROGRESS.md` & `CHECKLIST_STATUS.md` overview. |

