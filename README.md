# AI Game Master

FastAPI text adventure using Python, YAML, JSON sessions, and optional Ollama (`qwen3:4b`). The supplied repository was empty, so `world.yaml` and `RULES.md` are a clearly labeled temporary demonstration world. The referenced PDF, sample sessions, and walkthrough were not available.

Install: `py -m venv .venv; .venv\Scripts\Activate.ps1; pip install -r requirements.txt`. Copy `.env.example` to `.env` and set `MOCK_LLM=1` for no Ollama. Run `make run` or `uvicorn app:app --reload`, then open http://localhost:8000. Windows: `py -m pytest -q` and `py eval/run_eval.py`.

The API returns `{session_id,narration,state,room_description}`. Endpoints are GET `/api/health`, POST `/api/new`, POST `/api/turn`, plus simple `/api/save` and `/api/load`. Known limitations are basic keyword parsing, no authentication, one demo world, local JSON files, and no exact PDF-contract verification. Run `make eval` to create the honest local `eval_results.json`; metrics requiring missing supplied data remain null.
