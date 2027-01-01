from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from backend.content.atlas import ATLAS_DATA
from backend.content.hangul import HANGUL_DATA
from backend.content.readings import READINGS_DATA
from backend.content.resources import RESOURCES_DATA
from backend.content.soumatome import SOUMATOME_DATA
from backend.content.vocab import VOCAB_DATA


def build() -> None:
    docs_dir = ROOT / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)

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

    payload = {
        "hangul": HANGUL_DATA,
        "soumatome": SOUMATOME_DATA,
        "readings": READINGS_DATA,
        "atlas": ATLAS_DATA,
        "vocab": VOCAB_DATA,
        "resources": RESOURCES_DATA,
        "grammar_index": grammar_index,
    }

    (docs_dir / "content.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    index_html = (ROOT / "frontend" / "index.html").read_text(encoding="utf-8")
    index_html = index_html.replace("/static/styles.css", "./styles.css").replace(
        "/static/app.js", "./app.js"
    )
    (docs_dir / "index.html").write_text(index_html, encoding="utf-8")

    shutil.copy2(ROOT / "frontend" / "styles.css", docs_dir / "styles.css")
    shutil.copy2(ROOT / "frontend" / "app.js", docs_dir / "app.js")
    (docs_dir / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built static GitHub Pages bundle in {docs_dir}")


if __name__ == "__main__":
    build()
