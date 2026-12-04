"""Minimal OpenBark collection server: accepts audio + label metadata."""
import json, uuid, datetime, pathlib
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.staticfiles import StaticFiles

DATA = pathlib.Path(__file__).parent / "data"
DATA.mkdir(exist_ok=True)
SITUATIONS = {"doorbell", "stranger", "wants_food", "wants_out", "play", "alone",
              "other_dog", "pain_startle", "other"}
MAX_BYTES = 10 * 1024 * 1024

app = FastAPI(title="openbark-collect")

@app.post("/api/submit")
async def submit(audio: UploadFile = File(...), dog_id: str = Form(...),
                 breed: str = Form(""), age_years: float = Form(None),
                 sex: str = Form(""), size: str = Form(""),
                 situation: str = Form(...), outcome: str = Form(""),
                 consent: bool = Form(...)):
    if not consent:
        raise HTTPException(400, "consent required")
    if situation not in SITUATIONS:
        raise HTTPException(400, f"situation must be one of {sorted(SITUATIONS)}")
    blob = await audio.read()
    if not blob or len(blob) > MAX_BYTES:
        raise HTTPException(400, "audio empty or too large")
    clip_id = uuid.uuid4().hex
    ext = pathlib.Path(audio.filename or "clip.webm").suffix or ".webm"
    (DATA / f"{clip_id}{ext}").write_bytes(blob)
    meta = {"clip_id": clip_id, "dog_id": dog_id, "breed": breed, "age_years": age_years,
            "sex": sex, "size": size, "situation": situation, "outcome": outcome,
            "audio_file": f"{clip_id}{ext}", "license": "CC-BY-4.0",
            "submitted_utc": datetime.datetime.utcnow().isoformat() + "Z"}
    (DATA / f"{clip_id}.json").write_text(json.dumps(meta, indent=2))
    return {"ok": True, "clip_id": clip_id}

app.mount("/", StaticFiles(directory=pathlib.Path(__file__).parent.parent / "public", html=True))
