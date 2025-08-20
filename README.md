# AI Automation Assistant (Windows Desktop)

A Windows-first desktop application that plans, simulates, and executes complex, multi-step automations across the web and local apps (Notion, Obsidian, VS Code, Adobe, etc.), using local open-source models and cloud APIs behind a safety-first, multi-agent orchestration layer.

## Monorepo Structure
```
ai-automation-assistant/
├─ apps/
│  ├─ backend/          # FastAPI service (planner, simulate, execute)
│  └─ desktop-ui/       # Electron + Vite + React desktop UI
├─ .rules/              # Policy config (allowlists, permissions)
├─ runs/                # Per-run sandboxes (gitignored)
├─ artifacts/           # Exported artifacts (gitignored)
└─ README.md
```

## Quickstart (Windows)
### Prereqs
- Python 3.11+
- Node.js 20+
- (Optional) Playwright browsers: `python -m playwright install`
- (Optional) Ollama/LM Studio for local models (not required to start)

### 1) Backend
```powershell
cd apps/backend
python -m venv .venv
. .venv/Scripts/Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app:app --host 127.0.0.1 --port 5273 --reload
```

### 2) Desktop UI
```powershell
cd apps/desktop-ui
npm install
npm run dev
```
The Electron window will load the React app and talk to FastAPI at `http://127.0.0.1:5273`.

## Safety
- Human-in-the-loop approvals for risky actions.
- Per-run sandboxes in `runs/`.
- Secrets stored via Windows Credential Manager (planned) or `.env` for dev only.
- Egress allowlist/denylist policies in `.rules/policy.yml`.

## License
Apache-2.0
