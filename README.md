# 한결 · Korean Soumatome Studio

A succinct, comprehensive, mobile-friendly Korean study studio designed for learners with **English / Japanese / Chinese** backgrounds (aligned with **TOPIK 1–4**, **Sejong 1–3 / Dream Sower**, and **Vitamin Korean 1–3**).

## Features
- **Soumatome Daily Pacing Track** — 1–2 focused spreads per day (~15–25 min/day) with `JP / 中文` bridges, toggleable Romanization, Korean TTS audio, bookmarks, and quick spread checks.
- **Interlinear Reading Studio** — Short TOPIK 1–4 passages with color-coded phrase chunks, inline Romanization & English/JP/CN glosses, chunk/sentence/full-passage audio at `0.7× / 0.85× / 1.0×`, and **Reading Test Mode**.
- **Hangul Mnemonic Lab** — Shape-based EN/JP/CN mnemonics for consonants & vowels, 7-sound Batchim table, 6 essential sound-change rules, and a 5-second recall drill.
- **Visual Cheat-Sheet Atlas** — Searchable Master Grammar Tree, Question Words, Frequency Adverbs (`100% → 0%`), Pronouns & Contractions, 36 Core Verbs + Irregular Conjugation rules, and Conjunctions.
- **TOPIK Vocab & Anki Bridge** — Hanja/Japanese cognate shortcuts with one-click Anki `.tsv` export.

## Live Site (GitHub Pages)
Hosted statically from `/docs` — progress, bookmarks, and display preferences are saved locally in your browser (`localStorage`).

## Optional Local Run
```bash
python3 -m venv .venv
.venv/bin/pip install fastapi uvicorn pydantic
.venv/bin/uvicorn backend.main:app --host 127.0.0.1 --port 8774
```
To rebuild `/docs` after editing content in `backend/content/`:
```bash
.venv/bin/python scripts/build_static.py
```
