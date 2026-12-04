# openbark-collect

Phone-friendly web app for contributing dog bark recordings + context labels to OpenBark.

Flow: consent -> pick/create dog profile -> record 5-30 s -> label the situation -> submit.

## Run locally
    cd server && python3 -m venv .venv && . .venv/bin/activate
    pip install -r requirements.txt
    uvicorn app:app --reload
    # open http://localhost:8000

Uploads land in `server/data/` (audio + one JSON sidecar per clip, schema in openbark-dataset).

## Rules
- Never provoke, scare, or distress a dog to get a recording. Such clips are rejected.
- Location metadata is stripped; human speech is filtered before release.
- Contributors can delete their data at any time; deletions apply from the next dataset release.

## License

Code is triple-licensed: **0BSD OR MIT OR Apache-2.0**. Pick whichever you like.
See `LICENSE-0BSD`, `LICENSE-MIT`, `LICENSE-APACHE`.
Data and model weights: **CC0-1.0** (public domain). Citation appreciated, not required.
