# Backend (FastAPI)

Endpoints:
- `POST /plan` — returns a draft plan (DAG of ActionSpec steps)
- `POST /simulate` — dry-run the plan, no side-effects
- `POST /execute` — execute steps via tool adapters (stubbed safe operations)

Run:
```powershell
python -m venv .venv
. .venv/Scripts/Activate.ps1
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 5273 --reload
```
