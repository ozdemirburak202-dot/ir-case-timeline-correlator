from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_HIGHLIGHTS = ("başarısız", "failed", "privilege", "exfiltration", "dış ip")


def parse_to_utc(ts_value: str) -> datetime:
    dt = datetime.fromisoformat(ts_value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def load_config(config_path: str | None) -> dict[str, Any]:
    defaults: dict[str, Any] = {
        "title": "Olay Müdahale Zaman Çizelgesi (UTC)",
        "highlight_keywords": list(DEFAULT_HIGHLIGHTS),
    }
    if not config_path:
        return defaults
    loaded = json.loads(Path(config_path).read_text(encoding="utf-8"))
    defaults.update(loaded)
    return defaults


def build_timeline(
    events: list[dict[str, Any]],
    title: str = "Olay Müdahale Zaman Çizelgesi (UTC)",
    highlight_keywords: list[str] | tuple[str, ...] | None = None,
) -> str:
    keywords = [k.lower() for k in (highlight_keywords if highlight_keywords is not None else DEFAULT_HIGHLIGHTS)]
    enriched: list[tuple[datetime, dict[str, Any]]] = []
    for ev in events:
        if "ts" in ev:
            enriched.append((parse_to_utc(str(ev["ts"])), ev))

    enriched.sort(key=lambda pair: pair[0])
    lines = [f"# {title}", ""]
    for utc_dt, ev in enriched:
        source = str(ev.get("source", "unknown"))
        summary = str(ev.get("summary", ""))
        is_flagged = any(kw in summary.lower() or kw in source.lower() for kw in keywords)
        prefix = "⚠️ " if is_flagged else ""
        lines.append(f"- {prefix}`{utc_dt.isoformat()}` | **{source}** | {summary}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Olay zaman çizelgesi birleştirici")
    parser.add_argument("--input", required=True, help="Zaman damgalı olaylar JSON dosyası")
    parser.add_argument("--config", default=None, help="Ayar JSON dosyası")
    args = parser.parse_args()

    cfg = load_config(args.config)
    events = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(
        build_timeline(
            events,
            title=str(cfg["title"]),
            highlight_keywords=cfg["highlight_keywords"],
        )
    )


if __name__ == "__main__":
    main()
