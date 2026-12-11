# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 11.12.2026 23:19 (Wien), Spiele 11.12. bis 13.12.2026

## Datenbasis
- Elo: ClubElo live (589 Teams zugeordnet)
- Ergebnisbasis: 40933 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1158 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-185 Elo, 2 Sp.), Gibraltar (-350 Elo, 51 Sp.), Hungary (-120 Elo, 4 Sp.), Iceland (-115 Elo, 4 Sp.), San-Marino (-470 Elo, 28 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 933 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.41 Tore je Team bei Gleichstand, Steigung 0.833 (fest an ClubElo-Siegerwartung, 171 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 48 Elo, Heimteam Außenseiter 76 Elo (reiner Fit 45 / 80, Tore 1.42; Richtung Prior geschrumpft)
- xG: Liga-xG für 0 Teams, Europapokal-xG aus 294 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 297 | 3.54 | 3.01 | ×1.116 | 50 % |
| Conference League | 339 | 2.64 | 3.01 | ×0.915 | 48 % |
| Europa League | 297 | 2.86 | 2.97 | ×0.975 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 451 | 65.9 % | 61.7 % |
| Heimteam Außenseiter | 479 | 31.7 % | 30.4 % |

## Value-Kandidaten (Bet365)
Keine Wette über der Schwelle (Edge ≥ 5 %, Abweichung zu Pinnacle ≤ 15 Pp.).

Keine bewertbaren Spiele im Zeitraum (0 angesetzt).

## Schattentest (gespeicherte Vorhersagen vor Anstoß)
- 196 Spiele ausgewertet, Log-Loss 1X2 Modell 0.967
- Gegen Pinnacle (196 Spiele): Modell 0.967 vs. Pinnacle 0.946 (kleiner = besser)
- Value-Wetten: 280, Ergebnis -5.79 Einheiten, ROI -2.1 %
- Kleine Stichproben schwanken stark – erst ab ~150 Spielen aussagekräftig.

## Methode (Kurzfassung)
Elo-Stärke (ClubElo, solange gesperrt eigene Fortschreibung ab letztem ClubElo-Stand) → Tormatrix (Poisson, Dixon-Coles). Torniveau, Steigung und Heimvorteil (getrennt für Heim-Favorit und Heim-Außenseiter) per Maximum Likelihood an Europapokal-Hauptrunden mit Vor-Spiel-Elo geschätzt, Qualifikation ausgeschlossen. xG-Korrektur: 50% des Residuums (xG-Differenz minus Elo-Erwartung) × n/(n+10), max. ±100 Elo. Tempo aus Liga-xG verschiebt nur Über/Unter. Annahmen (Prior, Anteile) sind im Code als Konstanten markiert und werden über den Schattentest überprüft.
