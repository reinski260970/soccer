import json
from datetime import datetime, timezone

import pytest

from oddswatch.challenge_tip import build, load, write

NOW = datetime(2026, 12, 21, 20, tzinfo=timezone.utc)
TIP = {"event": "A vs B", "league": "L", "league_text": "Liga", "kickoff": "2027-01-02T15:30:00+01:00",
       "market": "Over / Under · Goals", "selection": "Over 2.5", "selection_text": "Über 2,5 Tore",
       "bookmaker": "Bet365", "odds": 2, "fair": 1.868, "stake": 10}


def test_numbers_continue_and_duplicates_fail(tmp_path):
    (tmp_path / "reports/telegram_outbox").mkdir(parents=True)
    from oddswatch.export_sharpery import COLUMNS
    (tmp_path / "tips.csv").write_text(",".join(COLUMNS) + "\n", encoding="utf-8")
    for i, sel in enumerate(["Over 2.5", "Over 3.5"], 1):
        rows = load(tmp_path)
        n, text, row, exp = build({**TIP, "selection": sel}, rows, NOW)
        write(n, text, row, exp, rows, tmp_path)
        assert n == i and f"Tipp #{i}" in text and f"Tipp #{i};" in row["Notes"]
    assert "Sa 02.01.2027, 15:30 Uhr" in text and "+7,07 %" in text and "10 €" in text
    assert json.loads((tmp_path / "reports/telegram_outbox/tipp-002.json").read_text(encoding="utf-8"))
    with pytest.raises(ValueError):
        build(TIP, load(tmp_path), NOW)
