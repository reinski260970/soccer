"""Alle Challenge-Tipps (challenge/tips.csv, Sharpery-Spalten) als Sharpery-Excel.

Aufruf: python -m oddswatch.challenge_export <ausgabe.xlsx>
"""
import csv
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font

from .export_sharpery import COLUMNS

NUMERIC = {"Opening Odds", "Bet Odds", "Closing Novig Odds", "EV %", "CLV %", "Stake", "Liquidity"}


def export(out, src=Path("challenge/tips.csv")):
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    wb = Workbook()
    ws = wb.active
    ws.title = "Bets"
    ws.append(COLUMNS)
    for r in rows:
        ws.append([(float(r[c]) if c in NUMERIC else r[c]) if r[c] else None for c in COLUMNS])
    for row in ws.iter_rows():
        for c in row:
            c.font = Font(name="Arial", size=10, bold=c.row == 1)
    for col in ws.columns:
        width = max(len(str(c.value or "")) for c in col)
        ws.column_dimensions[col[0].column_letter].width = min(max(width + 2, 10), 60)
    ws.freeze_panes = "A2"
    wb.save(out)
    return len(rows)


if __name__ == "__main__":
    print(export(sys.argv[1]), "Tipps exportiert")
