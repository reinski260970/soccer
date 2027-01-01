# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 01.01.2027 14:54 (Wien), Spiele 01.01. bis 03.01.2027

## Datenbasis
- Elo: ClubElo live (544 Teams zugeordnet)
- Ergebnisbasis: 41526 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1159 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-190 Elo, 2 Sp.), Gibraltar (-350 Elo, 52 Sp.), Hungary (-120 Elo, 4 Sp.), Iceland (-115 Elo, 4 Sp.), Norway (+0 Elo, 136 Sp.), San-Marino (-465 Elo, 28 Sp.), Sweden (-75 Elo, 114 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 951 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.41 Tore je Team bei Gleichstand, Steigung 0.833 (fest an ClubElo-Siegerwartung, 171 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 52 Elo, Heimteam Außenseiter 72 Elo (reiner Fit 50 / 75, Tore 1.42; Richtung Prior geschrumpft)
- xG: Liga-xG für 0 Teams, Europapokal-xG aus 312 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 297 | 3.54 | 3.02 | ×1.114 | 50 % |
| Conference League | 357 | 2.66 | 3.03 | ×0.915 | 48 % |
| Europa League | 297 | 2.86 | 2.97 | ×0.974 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 463 | 66.3 % | 62.3 % |
| Heimteam Außenseiter | 485 | 31.3 % | 29.9 % |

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
