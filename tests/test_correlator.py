from correlator import build_timeline


def test_timeline_ordering_utc() -> None:
    events = [
        {"ts": "2026-12-03T10:10:00+00:00", "source": "edr", "summary": "İkinci olay"},
        {"ts": "2026-12-03T12:00:00+03:00", "source": "auth", "summary": "İlk olay (09:00 UTC)"},
    ]
    report = build_timeline(events)
    lines = [line for line in report.splitlines() if line.startswith("- ")]
    assert "İlk olay" in lines[0]
    assert "İkinci olay" in lines[1]
