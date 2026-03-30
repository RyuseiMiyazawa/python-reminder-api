from __future__ import annotations

import json


def health() -> str:
    return "ok"


def reminders_json() -> str:
    return json.dumps(
        [
            {"id": 1, "title": "send invoice", "done": False},
            {"id": 2, "title": "review PR", "done": True},
        ]
    )
