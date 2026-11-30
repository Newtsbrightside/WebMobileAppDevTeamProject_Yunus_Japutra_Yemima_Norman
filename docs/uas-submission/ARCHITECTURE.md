# Finishline System Architecture (Criterion E2)

## High-Level Architecture Diagram

```mermaid
flowchart LR
  subgraph Clients["Client Layer"]
    Web["Web App\nReact + Vite (GitHub Pages)\nsrc/api/api.js"]
    Mobile["Mobile App\nExpo SDK 58 / Expo Go\nmobile-app/lib/api.js"]
  end

  subgraph Railway["Backend Layer (Railway)"]
    API["Express.js REST API\nbackend/server.js"]
    Auth["JWT Auth & RBAC\nbackend/middleware/auth.js"]
    Routes["Routes: auth, shoes,\norders, messages, ai"]
    Static["Static Shoe Images\n/images/*.jpg"]
  end

  subgraph DataAI["Data & External AI"]
    DB[("SQLite / libsql (Turso)\nbackend/database.js\nusers, shoes, orders,\norder_items, messages")]
    LLM["Google Gemini API\n(gemini-3-flash-preview)\nServer-side + 503 fallback"]
  end

  Web -->|"HTTPS + CORS\nAuthorization: Bearer JWT"| API
  Mobile -->|"HTTPS\nAuthorization: Bearer JWT"| API
  API --> Auth --> Routes
  API --> Static
  Routes -->|"Parameterized SQL\n& Transactions"| DB
  Routes -->|"POST /api/ai/fit-advice\n20s timeout + 503 fallback"| LLM
```

## Key Technology Choices

1. **Single Shared Express + `libsql` Backend (`backend/`)**:
   - **Why:** Serving both the React web app and the Expo Go mobile app from one REST API guarantees a single source of truth for inventory, split-foot sizing (`left_size` / `right_size`), user-isolated orders (`WHERE user_id = req.user.id`), and server-computed prices/totals.
   - **Database:** `libsql` uses the same SQLite API locally (`finishline.db`) and seamlessly connects to hosted Turso when `TURSO_DATABASE_URL` is configured, with non-destructive schema migrations via `ensureColumn()`.

2. **Server-Side AI Proxy with Deterministic Fallback (`backend/routes/ai.js`)**:
   - **Why:** `OPENROUTER_API_KEY` stays strictly on Railway—never bundled into `VITE_` or `EXPO_PUBLIC_` client code where anyone could extract it.
   - **Safety:** The server pre-filters in-stock shoes that fit both feet, validates every LLM pick against the database, and falls back to `ruleBasedPicks` (HTTP 503 with `fallback_picks`) if the API key is missing, times out (20s), or rate-limits—so the UI never crashes.

