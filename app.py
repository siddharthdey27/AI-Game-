import json, os
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from game_engine import load_world, new_state, describe, apply_actions
from llm import get_actions

app = FastAPI(title="AI Game Master"); WORLD = load_world(); SESSION_DIR = Path("sessions"); SESSION_DIR.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")
class Command(BaseModel): session_id: str = "default"; command: str
class Session(BaseModel): session_id: str = "default"
def path(sid): return SESSION_DIR / (sid.replace("/", "_") + ".json")
def read(sid): return json.loads(path(sid).read_text(encoding="utf-8")) if path(sid).exists() else new_state(WORLD)
def save(sid, state): path(sid).write_text(json.dumps(state, indent=2), encoding="utf-8")
def view(sid, state, narration=""): return {"session_id": sid, "narration": narration, "state": state, "room_description": describe(state, WORLD)}
@app.get("/api/health")
def health(): return {"ok": True, "llm": "mock" if os.getenv("MOCK_LLM", "0") == "1" else os.getenv("LLM_MODEL", "qwen3:4b")}
@app.post("/api/new")
def new(session: Session):
    state = new_state(WORLD); save(session.session_id, state); return view(session.session_id, state, "A new game begins. " + describe(state, WORLD))
@app.post("/api/turn")
def turn(command: Command):
    state = read(command.session_id)
    try:
        actions = get_actions(command.command); valid = {"move", "take", "drop", "use", "buy", "sell", "talk", "look"}; actions = [x for x in actions if isinstance(x, dict) and x.get("action") in valid]
    except Exception: return view(command.session_id, state, "I could not understand that command. Try again.")
    results = apply_actions(state, WORLD, actions); save(command.session_id, state); return view(command.session_id, state, " ".join(x["message"] for x in results))
@app.post("/api/save")
def save_api(session: Session): state = read(session.session_id); save(session.session_id, state); return view(session.session_id, state, "Game saved.")
@app.post("/api/load")
def load_api(session: Session): return view(session.session_id, read(session.session_id), "Game loaded.")
@app.get("/")
def index(): return FileResponse("static/index.html")
