from __future__ import annotations

import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient


@pytest.fixture()
def client(tmp_path: Path):
    db_file = tmp_path / "test_study.db"
    os.environ["KOREAN_STUDY_DB"] = str(db_file)
    from backend.main import app

    with TestClient(app) as c:
        yield c
    os.environ.pop("KOREAN_STUDY_DB", None)


def test_health_and_frontend(client: TestClient):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Korean TOPIK 1–6 Studio" in idx.text
    assert 'name="referrer" content="no-referrer"' in idx.text


def test_content_structure(client: TestClient):
    r = client.get("/api/content")
    assert r.status_code == 200
    data = r.json()

    assert len(data["hangul"]["basic_consonants"]) == 14
    assert len(data["hangul"]["tense_consonants"]) == 5
    assert len(data["hangul"]["basic_vowels"]) == 10
    assert len(data["hangul"]["compound_vowels"]) == 11
    assert len(data["hangul"]["sound_changes"]) == 6

    assert len(data["soumatome"]["levels"]) == 5
    assert data["soumatome"]["pacing_guide"]["current_beacon"]["day_id"] == "t2-w3-d1"

    assert len(data["readings"]) >= 14
    marriage = next(p for p in data["readings"] if p["id"] == "r-t2-marriage")
    assert marriage["title_ko"] == "결혼하지 않아요"
    assert len(marriage["sentences"]) >= 3
    assert all(chunk["romaja"] for s in marriage["sentences"] for chunk in s["chunks"])

    assert len(data["atlas"]["core_verbs"]) == 36
    assert len(data["grammar_index"]) >= 140


def test_progress_bookmarks_and_preferences(client: TestClient):
    r = client.post("/api/progress", json={"item_type": "day", "item_id": "t2-w3-d1", "completed": True})
    assert r.status_code == 200

    r = client.post("/api/progress", json={"item_type": "reading", "item_id": "r-t2-marriage", "completed": True})
    assert r.status_code == 200

    bm = client.post(
        "/api/bookmarks",
        json={"item_type": "grammar", "item_id": "g-gedoeda", "label": "V-게 되다"},
    )
    assert bm.status_code == 200
    assert bm.json()["bookmarked"] is True

    pref = client.post("/api/preferences", json={"key": "tts_rate", "value": "0.7"})
    assert pref.status_code == 200

    st = client.get("/api/state").json()
    assert "t2-w3-d1" in st["progress"]["day"]
    assert "r-t2-marriage" in st["progress"]["reading"]
    assert any(b["item_id"] == "g-gedoeda" for b in st["bookmarks"])
    assert st["preferences"]["tts_rate"] == "0.7"

    # Toggle bookmark off
    bm2 = client.post(
        "/api/bookmarks",
        json={"item_type": "grammar", "item_id": "g-gedoeda", "label": "V-게 되다"},
    )
    assert bm2.json()["bookmarked"] is False


def test_anki_export(client: TestClient):
    r = client.get("/api/export/anki?scope=vocab&level=topik2")
    assert r.status_code == 200
    assert "text/plain" in r.headers["content-type"]
    lines = r.text.strip().splitlines()
    assert len(lines) >= 8
    assert "\t" in lines[0]

    r2 = client.get("/api/export/anki?scope=grammar&level=all")
    assert r2.status_code == 200
    assert len(r2.text.strip().splitlines()) >= 18
