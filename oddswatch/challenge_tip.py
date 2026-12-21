"""Challenge-Tipp mit fortlaufender Nummer anlegen: Eintrag in challenge/tips.csv + Telegram-Text.

Aufruf: python -m oddswatch.challenge_tip tipp.json [--write]
Ohne --write nur Vorschau. Die Nummer ist die höchste "Tipp #n" in Notes plus 1.
tipp.json: event, league, league_text, kickoff (ISO mit Zeitzone), market, selection,
market wie in Sharpery (Totals, Moneyline, 1X2), sonst wird die Wette als Moneyline importiert;
selection_text, bookmaker, odds, fair; optional stake (sonst 25 EUR), sport, side, placed_at
"""
import csv
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from .export_sharpery import COLUMNS

ROOT = Path("challenge")
STAKE = 25  # fixer Einsatz je Tipp in EUR, festgelegt am 21.12.2026
DAYS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def de(x, n):
    return f"{x:.{n}f}".replace(".", ",")


def load(root=ROOT):
    with open(root / "tips.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def next_number(rows):
    nums = [int(m.group(1)) for r in rows if (m := re.search(r"Tipp #(\d+)", r["Notes"]))]
    return max(nums, default=0) + 1


def build(t, rows, now=None):
    now = now or datetime.now(timezone.utc)
    ko = datetime.fromisoformat(t["kickoff"])
    if ko.tzinfo is None:
        raise ValueError("kickoff braucht eine Zeitzone")
    if ko <= now:
        raise ValueError("Anstoß ist schon vorbei")
    utc = ko.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if any((r["Event"], r["Kickoff"], r["Selection"]) == (t["event"], utc, t["selection"]) for r in rows):
        raise ValueError("Tipp ist schon in der Liste")
    n = next_number(rows)
    odds, fair, stake = float(t["odds"]), float(t["fair"]), float(t.get("stake", STAKE))
    ev = (odds / fair - 1) * 100
    if ev <= 0:
        raise ValueError("Kein Value")
    w = ko.astimezone(ZoneInfo("Europe/Vienna"))
    sport = t.get("sport", "Soccer")
    icon = {"Soccer": "⚽", "Ice Hockey": "🏒", "Basketball": "🏀", "Tennis": "🎾", "Handball": "🤾"}.get(sport, "🏅")
    text = "\n".join([
        f"🎯 VALUEBET CHALLENGE | Tipp #{n}", "",
        f"{icon} {t['event'].replace(' vs ', ' – ')}", f"🏆 {t['league_text']}",
        f"🕐 {DAYS[w.weekday()]} {w:%d.%m.%Y, %H:%M} Uhr", "",
        f"📌 {t['selection_text']}", f"💰 Quote: {de(odds, 2)} ({t['bookmaker']})",
        f"📊 Faire Quote (No-Vig): {de(fair, 3)}", f"📈 Value: +{de(ev, 2)} %",
        f"💵 Einsatz: {de(stake, 0 if stake == int(stake) else 2)} €", "",
        f"⚠️ Unter {de(fair, 2)} kein Value mehr",
        "🔞 Keine Gewinngarantie. Setze nur, was du verlieren kannst."])
    row = dict.fromkeys(COLUMNS, "")
    row.update({"Placed At": t.get("placed_at") or now.strftime("%Y-%m-%dT%H:%M:%SZ"), "Kickoff": utc,
                "Event": t["event"], "Sport": sport, "League": t["league"], "Market": t["market"],
                "Selection": t["selection"], "Period": "Regular Time" if sport == "Soccer" else "Game",
                "Bookmaker": t["bookmaker"], "Bet Odds": odds, "EV %": round(ev, 2), "Stake": stake,
                "Result": "pending", "Live": "no", "Side": t.get("side", ""),
                "Notes": f"Tipp #{n}; Referenzquote No-Vig bei Erfassung {fair}",
                "Tags": "YOUTOUBE Challenge 3.0;valuebet-challenge"})
    return n, text, row, ko.isoformat()


def write(n, text, row, expires, rows, root=ROOT):
    with open(root / "tips.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLUMNS)
        w.writeheader()
        w.writerows(rows + [row])
    (root / f"reports/telegram_outbox/tipp-{n:03d}.json").write_text(
        json.dumps({"telegram_text": text, "expires_at": expires}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")


if __name__ == "__main__":
    rows = load()
    n, text, row, expires = build(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), rows)
    print(text)
    if "--write" in sys.argv:
        write(n, text, row, expires, rows)
