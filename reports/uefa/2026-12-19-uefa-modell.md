# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 19.12.2026 11:58 (Wien), Spiele 19.12. bis 21.12.2026

## Datenbasis
- Elo: ClubElo live (590 Teams zugeordnet)
- Ergebnisbasis: 41239 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1159 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-185 Elo, 2 Sp.), Gibraltar (-350 Elo, 52 Sp.), Hungary (-115 Elo, 4 Sp.), Iceland (-115 Elo, 4 Sp.), San-Marino (-465 Elo, 28 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 951 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.39 Tore je Team bei Gleichstand, Steigung 0.838 (fest an ClubElo-Siegerwartung, 172 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 52 Elo, Heimteam Außenseiter 72 Elo (reiner Fit 50 / 75, Tore 1.40; Richtung Prior geschrumpft)
- xG: Liga-xG für 0 Teams, Europapokal-xG aus 312 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 297 | 3.54 | 2.98 | ×1.123 | 50 % |
| Conference League | 357 | 2.66 | 2.99 | ×0.922 | 48 % |
| Europa League | 297 | 2.86 | 2.94 | ×0.981 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 467 | 66.4 % | 62.2 % |
| Heimteam Außenseiter | 481 | 31.0 % | 29.7 % |

## Value-Kandidaten (Bet365)
Keine Wette über der Schwelle (Edge ≥ 5 %, Abweichung zu Pinnacle ≤ 15 Pp.).

Keine bewertbaren Spiele im Zeitraum (0 angesetzt).

## Schattentest (gespeicherte Vorhersagen vor Anstoß)
- 214 Spiele ausgewertet, Log-Loss 1X2 Modell 0.952
- Gegen Pinnacle (213 Spiele): Modell 0.956 vs. Pinnacle 0.938 (kleiner = besser)
- Value-Wetten: 301, Ergebnis -3.29 Einheiten, ROI -1.1 %
- Kleine Stichproben schwanken stark – erst ab ~150 Spielen aussagekräftig.

## Methode (Kurzfassung)
Elo-Stärke (ClubElo, solange gesperrt eigene Fortschreibung ab letztem ClubElo-Stand) → Tormatrix (Poisson, Dixon-Coles). Torniveau, Steigung und Heimvorteil (getrennt für Heim-Favorit und Heim-Außenseiter) per Maximum Likelihood an Europapokal-Hauptrunden mit Vor-Spiel-Elo geschätzt, Qualifikation ausgeschlossen. xG-Korrektur: 50% des Residuums (xG-Differenz minus Elo-Erwartung) × n/(n+10), max. ±100 Elo. Tempo aus Liga-xG verschiebt nur Über/Unter. Annahmen (Prior, Anteile) sind im Code als Konstanten markiert und werden über den Schattentest überprüft.
