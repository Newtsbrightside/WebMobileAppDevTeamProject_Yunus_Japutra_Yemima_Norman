# Video & Live Demo Script — Finishline (Group 14)

## Part 1: 30-Minute Video Recording Guide

| Time | Section | Speaker(s) | What to Show & Say |
|---|---|---|---|
| **0:00–2:00** | **Intro, Problem & Roles** | All (Yunus leads) | Introduce Group 14 and **Finishline**—a sneaker store solving a real problem: people whose left and right feet are different sizes (e.g., L 9 / R 9.5). Explain roles: Web (Client + Admin) vs. Mobile (Expo Go Client). |
| **2:00–5:00** | **Architecture & Tech Choice (`E2`)** | Yunus | Show the Mermaid diagram in `docs/uas-submission/ARCHITECTURE.md`. Explain why one Express + `libsql` backend on Railway serves both Web and Mobile, and why OpenRouter AI runs strictly on the server. |
| **5:00–13:00** | **Live Walkthrough (`A1, A2, A3, C2, C3`)** | Yemima & Norman | 1) Open deployed Web App + Expo Go on phone.<br>2) Log in as `client` on Mobile, show `GET /api/shoes` real data.<br>3) Open AI Fit Advisor tab, enter `L 9 / R 9.5`, show AI recommendation (or safe fallback) + `AI-generated` label.<br>4) Place a split-size order on Mobile.<br>5) Switch to Web Admin (`admin`), show the order immediately appearing with `"Different size per foot"`, update status to `Shipped`, and show `Shipped` on Mobile Orders tab.<br>6) Admin creates/edits a shoe (`AddShoe.jsx`) and verifies it appears on Mobile. |
| **13:00–25:00** | **Code Walkthrough (~4 min/member) (`B1, B2, B3, C1`)** | All 4 | - **Yunus (~3–4 min):** `backend/server.js`, `backend/database.js` (`libsql`, `ensureColumn`), `backend/routes/orders.js` (transaction + stock locking), `backend/routes/ai.js`.<br>- **Yemima (~3–4 min):** `src/pages/Dashboard.jsx`, `src/components/FitAdvisorModal.jsx`, `mobile-app/app/(tabs)/index.js`, `mobile-app/app/shoe/[id].js`.<br>- **Calvin (~3–4 min):** Admin inventory/order management in `src/pages/Dashboard.jsx`, `src/pages/AddShoe.jsx`, `backend/routes/shoes.js`.<br>- **Norman (~3–4 min):** `backend/middleware/auth.js` (JWT + 401/403), `src/context/AuthContext.jsx`, `mobile-app/lib/session.js` (`expo-secure-store`), `mobile-app/lib/api.js`. |
| **25:00–28:00** | **Hosting & Git History (`D1, D2`)** | Yunus & Norman | Show Railway dashboard (**variable NAMES ONLY—never reveal secret values!**), `/api/health` in browser, GitHub Pages live URL, and GitHub commit history (`git shortlog -sn` / Contributors). |
| **28:00–30:00** | **Hard Bug + AI Verification** | All | Explain one hard bug solved (e.g., removing the `x-role` header bypass so role comes strictly from verified JWT, or `libsql` crashing on JS booleans → using `1`/`0`). Explain how AI coding agent output was verified with API smoke tests, `npm run build`, and `expo export`. |

---

## Part 2: 5-Minute Live Demo Runbook (`E1`)

1. **Pre-demo (5 min before):** Open `https://webmobileappdevteamprojectyunusjaputrayemima-production.up.railway.app/api/health` to ensure Railway is warm. Have Web App open on laptop and Expo Go open on phone.
2. **0:00–0:45 (Problem & Architecture):** State the split-foot sizing problem and show both Web and Mobile hitting the same Railway URL.
3. **0:45–2:30 (Mobile Client Flow + AI):** On Expo Go, open AI Fit Advisor (`L 9 / R 9.5`), tap a recommended shoe, toggle split sizes, and place an order.
4. **2:30–4:00 (Web Admin Cross-Device Sync):** On Web logged in as `admin`, refresh Orders to show the phone order immediately, mark it `Shipped`, and pull-to-refresh on Expo Go to show `Shipped`.
5. **4:00–5:00 (Security & Wrap-up):** Highlight JWT isolation (`GET /api/orders/mine` vs `403` for clients on `/api/orders`) and server-side AI key protection.

---

## Part 3: Likely Q&A Questions & Answers (`E3`)

- **Yunus (Backend & DB):**
  - *Q: How do you prevent price tampering from the client?*  
    A: `POST /api/orders` ignores any price sent by the frontend and reads `shoe.price` directly from SQLite inside `db.transaction()`.
  - *Q: What happens if OpenRouter is down or has no API key?*  
    A: `backend/routes/ai.js` times out at 20s and returns HTTP 503 with deterministic `fallback_picks`, so the app never crashes.
- **Yemima (Frontend UI/UX & Mobile):**
  - *Q: How do you handle loading and network errors?*  
    A: Web shows loading/error banners with Retry (`StoreContext.jsx`); Mobile uses `LoadingView`, `EmptyView`, and `ErrorView` (`mobile-app/components/StateView.js`).
- **Calvin (Admin & Analytics):**
  - *Q: How does the admin know an order has different sizes per foot?*  
    A: `formatOrder` in `backend/routes/orders.js` computes `split_size: left !== right` and formats `selectedSize` as `"L 9 / R 9.5"`, displayed on the Admin Orders view.
- **Norman (Auth, State & Testing):**
  - *Q: Where is the JWT stored on mobile vs. web, and why?*  
    A: Encrypted in `expo-secure-store` (Keychain/Keystore) on iOS/Android (`mobile-app/lib/session.js`), and `localStorage` on web (`src/api/api.js`). Every 401 triggers `AuthError` / `finishline:session-expired` to log the user out cleanly.

