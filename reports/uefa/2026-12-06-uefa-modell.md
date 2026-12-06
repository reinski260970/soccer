# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 06.12.2026 15:39 (Wien), Spiele 06.12. bis 08.12.2026

## Datenbasis
- Elo: ClubElo live (589 Teams zugeordnet)
- Ergebnisbasis: 40693 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1157 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-180 Elo, 2 Sp.), Gibraltar (-350 Elo, 50 Sp.), Iceland (-115 Elo, 4 Sp.), San-Marino (-465 Elo, 28 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 879 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.39 Tore je Team bei Gleichstand, Steigung 0.838 (fest an ClubElo-Siegerwartung, 172 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 56 Elo, Heimteam Außenseiter 76 Elo (reiner Fit 55 / 80, Tore 1.40; Richtung Prior geschrumpft)
- xG: Liga-xG für 15 Teams, Europapokal-xG aus 240 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 279 | 3.54 | 3.00 | ×1.119 | 51 % |
| Conference League | 321 | 2.63 | 2.99 | ×0.919 | 48 % |
| Europa League | 279 | 2.79 | 2.94 | ×0.966 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 429 | 66.4 % | 62.6 % |
| Heimteam Außenseiter | 447 | 31.8 % | 30.0 % |

## Value-Kandidaten (Bet365)
| Anstoß | Spiel | Markt | Modell | Pinnacle | Quote | Edge |
|---|---|---|---|---|---|---|
| Di 08.12. 21:00 | Barcelona – Manchester City | U2.5 | 34 % | – | 4.33 | +47.4 % |
| Di 08.12. 21:00 | AS Roma – Sporting CP | 2 | 22 % | 18 % | 6.50 | +40.7 % |
| Di 08.12. 21:00 | Manchester United – RB Leipzig | U2.5 | 37 % | 29 % | 3.40 | +24.3 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | 2 | 29 % | 24 % | 4.20 | +23.9 % |
| Di 08.12. 18:45 | Viking – Feyenoord | U2.5 | 39 % | 31 % | 3.00 | +15.7 % |
| Di 08.12. 18:45 | Viking – Feyenoord | 1 | 44 % | 37 % | 2.60 | +15.1 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | 1 | 31 % | 25 % | 3.60 | +13.0 % |
| Di 08.12. 21:00 | AEK Athens FC – Galatasaray | 2 | 43 % | 37 % | 2.62 | +12.4 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | U2.5 | 39 % | 36 % | 2.75 | +7.6 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | 1 | 58 % | 51 % | 1.85 | +6.4 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | U2.5 | 39 % | 33 % | 2.75 | +5.9 % |

## Champions League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Di 08.12. 18:45 | Villarreal – Sabah FA | 1823 : 1548 | 3.13 : 0.78 | 83 % | 11 % | 6 % | 75 % | 52 % | 80 % / 12 % / 8 % |
| Di 08.12. 18:45 | Viking – Feyenoord | 1695 : 1726 | 1.74 : 1.44 | 44 % | 24 % | 31 % | 61 % | 63 % | 37 % / 25 % / 38 % |
| Di 08.12. 21:00 | Manchester United – RB Leipzig | 1819 : 1850 | 1.79 : 1.48 | 45 % | 24 % | 31 % | 63 % | 65 % | 47 % / 23 % / 30 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | 1875 : 1996 | 1.42 : 1.72 | 31 % | 24 % | 44 % | 61 % | 63 % | 25 % / 23 % / 52 % |
| Di 08.12. 21:00 | Bayern München – Slavia Praha | 2036 : 1773 | 3.08 : 0.81 | 82 % | 12 % | 6 % | 75 % | 53 % | 83 % / 11 % / 6 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | 1811 : 1807 | 1.79 : 1.39 | 46 % | 24 % | 29 % | 61 % | 63 % | 54 % / 22 % / 24 % |
| Di 08.12. 21:00 | AS Roma – Sporting CP | 1889 : 1819 | 2.08 : 1.23 | 56 % | 22 % | 22 % | 64 % | 62 % | 61 % / 21 % / 18 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | 2063 : 1989 | 2.15 : 1.25 | 58 % | 21 % | 21 % | 66 % | 63 % | 51 % / 21 % / 28 % |
| Di 08.12. 21:00 | AEK Athens FC – Galatasaray | 1702 : 1814 | 1.48 : 1.72 | 33 % | 24 % | 43 % | 62 % | 64 % | 37 % / 26 % / 37 % |

<details><summary>Herleitung je Team</summary>

- **Villarreal**: Elo 1805 → 1823; Liga (football-data-xg, 14 Sp.): xG 1.81:1.21/Sp., Elo-Erwartung +0.15; Europapokal (5 Sp.): xG-Residuum -0.05/Sp.; xG-Korrektur +18 Elo; Tempo ×1.01
- **Sabah FA**: Elo 1567 → 1548; Europapokal (5 Sp.): xG-Residuum -0.65/Sp.; xG-Korrektur -19 Elo
- **Viking**: Elo 1709 → 1695; Liga (matchpulse, 29 Sp.): xG 2.11:1.16/Sp., Elo-Erwartung +1.09; Europapokal (5 Sp.): xG-Residuum -0.65/Sp.; xG-Korrektur -14 Elo; Tempo ×1.01
- **Feyenoord**: Elo 1690 → 1726; Liga (matchpulse, 15 Sp.): xG 2.53:1.16/Sp., Elo-Erwartung +0.69; Europapokal (5 Sp.): xG-Residuum +0.43/Sp.; xG-Korrektur +35 Elo; Tempo ×1.02
- **Manchester United**: Elo 1836 → 1819; Liga (football-data-xg, 13 Sp.): xG 1.68:2.04/Sp., Elo-Erwartung +0.04; Europapokal (5 Sp.): xG-Residuum +0.01/Sp.; xG-Korrektur -16 Elo; Tempo ×1.05
- **RB Leipzig**: Elo 1833 → 1850; Liga (matchpulse, 12 Sp.): xG 2.54:1.64/Sp., Elo-Erwartung +0.43; Europapokal (5 Sp.): xG-Residuum -0.08/Sp.; xG-Korrektur +17 Elo; Tempo ×1.04
- **Aston Villa**: Elo 1889 → 1875; Liga (football-data-xg, 13 Sp.): xG 1.44:1.68/Sp., Elo-Erwartung +0.24; Europapokal (5 Sp.): xG-Residuum +0.34/Sp.; xG-Korrektur -14 Elo; Tempo ×1.01
- **Paris Saint Germain**: Elo 1991 → 1996; Europapokal (5 Sp.): xG-Residuum +0.18/Sp.; xG-Korrektur +5 Elo
- **Bayern München**: Elo 2028 → 2036; Liga (matchpulse, 12 Sp.): xG 2.98:1.08/Sp., Elo-Erwartung +1.66; Europapokal (5 Sp.): xG-Residuum -0.05/Sp.; xG-Korrektur +8 Elo; Tempo ×1.03
- **Slavia Praha**: Elo 1750 → 1773; Europapokal (5 Sp.): xG-Residuum +0.80/Sp.; xG-Korrektur +23 Elo
- **Napoli**: Elo 1813 → 1811; Liga (football-data-xg, 13 Sp.): xG 1.76:1.16/Sp., Elo-Erwartung +0.37; Europapokal (5 Sp.): xG-Residuum -0.75/Sp.; xG-Korrektur -2 Elo; Tempo ×0.99
- **Club Brugge KV**: Elo 1812 → 1807; Liga (matchpulse, 13 Sp.): xG 2.41:1.11/Sp., Elo-Erwartung +1.21; Europapokal (5 Sp.): xG-Residuum -0.59/Sp.; xG-Korrektur -5 Elo; Tempo ×1.04
- **AS Roma**: Elo 1871 → 1889; Liga (football-data-xg, 13 Sp.): xG 2.51:1.30/Sp., Elo-Erwartung +0.71; Europapokal (5 Sp.): xG-Residuum -0.14/Sp.; xG-Korrektur +17 Elo; Tempo ×1.05
- **Sporting CP**: Elo 1853 → 1819; Liga (matchpulse, 13 Sp.): xG 1.63:0.96/Sp., Elo-Erwartung +1.54; Europapokal (5 Sp.): xG-Residuum +0.04/Sp.; xG-Korrektur -34 Elo; Tempo ×1.00
- **Barcelona**: Elo 2043 → 2063; Liga (football-data-xg, 15 Sp.): xG 3.17:1.03/Sp., Elo-Erwartung +1.63; Europapokal (5 Sp.): xG-Residuum -0.14/Sp.; xG-Korrektur +20 Elo; Tempo ×1.10
- **Manchester City**: Elo 1996 → 1989; Liga (football-data-xg, 13 Sp.): xG 1.88:1.20/Sp., Elo-Erwartung +0.88; Europapokal (5 Sp.): xG-Residuum +0.08/Sp.; xG-Korrektur -7 Elo; Tempo ×1.01
- **AEK Athens FC**: Elo 1696 → 1702; Liga (football-data-xg, 11 Sp.): xG 2.07:0.88/Sp., Elo-Erwartung +0.98; Europapokal (5 Sp.): xG-Residuum -0.07/Sp.; xG-Korrektur +7 Elo; Tempo ×1.02
- **Galatasaray**: Elo 1831 → 1814; Liga (matchpulse, 14 Sp.): xG 2.06:1.11/Sp., Elo-Erwartung +1.25; Europapokal (5 Sp.): xG-Residuum -0.34/Sp.; xG-Korrektur -17 Elo; Tempo ×1.03

</details>

## Schattentest (gespeicherte Vorhersagen vor Anstoß)
- 142 Spiele ausgewertet, Log-Loss 1X2 Modell 0.956
- Gegen Pinnacle (142 Spiele): Modell 0.956 vs. Pinnacle 0.934 (kleiner = besser)
- Value-Wetten: 208, Ergebnis +1.64 Einheiten, ROI +0.8 %
- Kleine Stichproben schwanken stark – erst ab ~150 Spielen aussagekräftig.

## Methode (Kurzfassung)
Elo-Stärke (ClubElo, solange gesperrt eigene Fortschreibung ab letztem ClubElo-Stand) → Tormatrix (Poisson, Dixon-Coles). Torniveau, Steigung und Heimvorteil (getrennt für Heim-Favorit und Heim-Außenseiter) per Maximum Likelihood an Europapokal-Hauptrunden mit Vor-Spiel-Elo geschätzt, Qualifikation ausgeschlossen. xG-Korrektur: 50% des Residuums (xG-Differenz minus Elo-Erwartung) × n/(n+10), max. ±100 Elo. Tempo aus Liga-xG verschiebt nur Über/Unter. Annahmen (Prior, Anteile) sind im Code als Konstanten markiert und werden über den Schattentest überprüft.
