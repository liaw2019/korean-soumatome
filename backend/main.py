from __future__ import annotations

import csv
import io
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.content.atlas import ATLAS_DATA
from backend.content.hangul import HANGUL_DATA
from backend.content.readings import READINGS_DATA
from backend.content.resources import RESOURCES_DATA
from backend.content.soumatome import SOUMATOME_DATA
from backend.content.vocab import VOCAB_DATA
from backend.db import get_all_state, init_db, set_preference, set_progress, toggle_bookmark

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title="HanGyeol · Korean Soumatome Studio", lifespan=lifespan)


class ProgressPayload(BaseModel):
    item_type: Literal["day", "reading", "hangul"]
    item_id: str = Field(..., min_length=1, max_length=64)
    completed: bool = True


class BookmarkPayload(BaseModel):
    item_type: Literal["grammar", "reading", "day", "vocab"]
    item_id: str = Field(..., min_length=1, max_length=80)
    label: str = Field(default="", max_length=120)
    note: str = Field(default="", max_length=240)


class PreferencePayload(BaseModel):
    key: Literal["current_day", "show_romanization", "show_jp_cn", "tts_rate"]
    value: str = Field(..., min_length=1, max_length=64)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/content")
def get_all_content():
    # Build a flat grammar index for the Master Grammar Tree & search
    grammar_index = []
    for lvl in SOUMATOME_DATA["levels"]:
        for week in lvl["weeks"]:
            for day in week["days"]:
                for g in day["grammar"]:
                    grammar_index.append(
                        {
                            "id": g["id"],
                            "pattern": g["pattern"],
                            "category": g.get("category", "General"),
                            "meaning": g["meaning"],
                            "jp_cn": g["jp_cn"],
                            "level_id": lvl["id"],
                            "level_badge": lvl["badge"],
                            "day_id": day["id"],
                            "day_label": day["day_label"],
                            "textbook_ref": day["textbook_ref"],
                        }
                    )
    return {
        "hangul": HANGUL_DATA,
        "soumatome": SOUMATOME_DATA,
        "readings": READINGS_DATA,
        "atlas": ATLAS_DATA,
        "vocab": VOCAB_DATA,
        "resources": RESOURCES_DATA,
        "grammar_index": grammar_index,
    }


@app.get("/api/state")
def read_state():
    return get_all_state()


@app.post("/api/progress")
def update_progress(payload: ProgressPayload):
    return set_progress(payload.item_type, payload.item_id, payload.completed)


@app.post("/api/bookmarks")
def update_bookmark(payload: BookmarkPayload):
    return toggle_bookmark(payload.item_type, payload.item_id, payload.label, payload.note)


@app.post("/api/preferences")
def update_preference(payload: PreferencePayload):
    return set_preference(payload.key, payload.value)


@app.get("/api/export/anki", response_class=PlainTextResponse)
def export_anki(
    scope: Literal["vocab", "grammar"] = Query("vocab"),
    level: Literal["all", "topik1", "topik2", "topik3", "topik4", "topik56"] = Query("all"),
):
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter="\t", lineterminator="\n")

    if scope == "vocab":
        for lvl in VOCAB_DATA["levels"]:
            if level != "all" and lvl["id"] != level:
                continue
            for item in lvl["items"]:
                front = f"{item['ko']} ({item['romaja']})"
                back = f"{item['en']} | Hanja: {item['hanja']} · JP: {item['jp']} | Ex: {item['ex']}"
                tags = f"korean {lvl['id']} hanja-bridge"
                writer.writerow([front, back, tags])
    elif scope == "grammar":
        for lvl in SOUMATOME_DATA["levels"]:
            if level != "all" and lvl["id"] != level:
                continue
            for week in lvl["weeks"]:
                for day in week["days"]:
                    for g in day["grammar"]:
                        ex_str = " / ".join(f"{e['ko']} ({e['en']})" for e in g["examples"][:2])
                        front = g["pattern"]
                        back = f"{g['meaning']} | {g['jp_cn']} | {ex_str}"
                        tags = f"korean grammar {lvl['id']} {day['id']}"
                        writer.writerow([front, back, tags])
    else:
        raise HTTPException(status_code=400, detail="Unsupported export scope")

    filename = f"korean-{scope}-{level}-anki.tsv"
    return PlainTextResponse(
        content=buf.getvalue(),
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
def serve_index():
    return FileResponse(str(FRONTEND_DIR / "index.html"))
