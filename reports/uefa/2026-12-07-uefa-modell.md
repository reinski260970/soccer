# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 07.12.2026 18:28 (Wien), Spiele 07.12. bis 09.12.2026

## Datenbasis
- Elo: ClubElo live (589 Teams zugeordnet)
- Ergebnisbasis: 40810 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1157 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-185 Elo, 2 Sp.), Gibraltar (-350 Elo, 50 Sp.), Hungary (-120 Elo, 4 Sp.), Iceland (-115 Elo, 4 Sp.), San-Marino (-465 Elo, 28 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 879 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.39 Tore je Team bei Gleichstand, Steigung 0.838 (fest an ClubElo-Siegerwartung, 172 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 56 Elo, Heimteam Außenseiter 76 Elo (reiner Fit 55 / 80, Tore 1.40; Richtung Prior geschrumpft)
- xG: Liga-xG für 31 Teams, Europapokal-xG aus 240 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 279 | 3.54 | 3.00 | ×1.119 | 51 % |
| Conference League | 321 | 2.63 | 2.99 | ×0.919 | 48 % |
| Europa League | 279 | 2.79 | 2.94 | ×0.966 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 425 | 66.6 % | 62.8 % |
| Heimteam Außenseiter | 451 | 31.9 % | 30.2 % |

## Value-Kandidaten (Bet365)
| Anstoß | Spiel | Markt | Modell | Pinnacle | Quote | Edge |
|---|---|---|---|---|---|---|
| Di 08.12. 21:00 | AS Roma – Sporting CP | 2 | 22 % | 16 % | 6.50 | +40.7 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | U2.5 | 34 % | – | 3.75 | +27.6 % |
| Mi 09.12. 18:45 | Slovan Bratislava – Shakhtar Donetsk | 1 | 25 % | 19 % | 5.00 | +24.6 % |
| Di 08.12. 21:00 | Manchester United – RB Leipzig | U2.5 | 37 % | 29 % | 3.40 | +24.6 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | 2 | 30 % | 23 % | 4.20 | +24.0 % |
| Mi 09.12. 18:45 | Real Betis – Como | 1 | 45 % | 35 % | 2.62 | +17.8 % |
| Mi 09.12. 21:00 | Lens – Bodo/Glimt | U2.5 | 39 % | 32 % | 3.00 | +16.0 % |
| Di 08.12. 18:45 | Viking – Feyenoord | U2.5 | 39 % | 31 % | 3.00 | +15.6 % |
| Di 08.12. 21:00 | AEK Athens FC – Galatasaray | 2 | 43 % | 37 % | 2.60 | +11.5 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | 1 | 57 % | 48 % | 1.91 | +9.8 % |
| Di 08.12. 21:00 | Bayern München – Slavia Praha | 2 | 6 % | 6 % | 17.00 | +8.4 % |
| Mi 09.12. 21:00 | Borussia Dortmund – Inter | U2.5 | 39 % | 33 % | 2.75 | +8.2 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | U2.5 | 39 % | 35 % | 2.75 | +7.6 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | 1 | 31 % | 26 % | 3.40 | +6.8 % |
| Mi 09.12. 21:00 | PSV Eindhoven – Atletico Madrid | U2.5 | 39 % | 34 % | 2.75 | +6.0 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | U2.5 | 38 % | 33 % | 2.75 | +5.9 % |

## Champions League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Di 08.12. 18:45 | Villarreal – Sabah FA | 1823 : 1547 | 3.13 : 0.78 | 83 % | 11 % | 6 % | 75 % | 52 % | 81 % / 11 % / 7 % |
| Di 08.12. 18:45 | Viking – Feyenoord | 1695 : 1725 | 1.74 : 1.43 | 44 % | 24 % | 31 % | 61 % | 63 % | 41 % / 24 % / 35 % |
| Di 08.12. 21:00 | Manchester United – RB Leipzig | 1819 : 1849 | 1.79 : 1.47 | 45 % | 24 % | 31 % | 63 % | 65 % | 48 % / 22 % / 30 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | 1875 : 1996 | 1.42 : 1.72 | 31 % | 24 % | 44 % | 61 % | 63 % | 26 % / 24 % / 50 % |
| Di 08.12. 21:00 | Bayern München – Slavia Praha | 2036 : 1773 | 3.08 : 0.81 | 82 % | 12 % | 6 % | 74 % | 53 % | 84 % / 10 % / 6 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | 1811 : 1807 | 1.79 : 1.39 | 46 % | 24 % | 30 % | 62 % | 63 % | 54 % / 22 % / 23 % |
| Di 08.12. 21:00 | AS Roma – Sporting CP | 1889 : 1819 | 2.08 : 1.23 | 56 % | 22 % | 22 % | 64 % | 62 % | 65 % / 19 % / 16 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | 2063 : 1989 | 2.15 : 1.25 | 57 % | 21 % | 21 % | 66 % | 63 % | 48 % / 22 % / 30 % |
| Di 08.12. 21:00 | AEK Athens FC – Galatasaray | 1702 : 1814 | 1.48 : 1.72 | 33 % | 24 % | 43 % | 62 % | 64 % | 36 % / 27 % / 37 % |
| Mi 09.12. 18:45 | Real Betis – Como | 1810 : 1836 | 1.74 : 1.40 | 45 % | 24 % | 31 % | 61 % | 63 % | 35 % / 25 % / 40 % |
| Mi 09.12. 18:45 | Slovan Bratislava – Shakhtar Donetsk | 1516 : 1689 | 1.27 : 1.91 | 25 % | 23 % | 52 % | 62 % | 62 % | 19 % / 23 % / 59 % |
| Mi 09.12. 21:00 | Liverpool – FC Porto | 1947 : 1830 | 2.27 : 1.10 | 63 % | 20 % | 17 % | 66 % | 60 % | 64 % / 20 % / 16 % |
| Mi 09.12. 21:00 | Arsenal – Real Madrid | 2017 : 2013 | 1.78 : 1.38 | 46 % | 24 % | 29 % | 61 % | 63 % | 43 % / 23 % / 33 % |
| Mi 09.12. 21:00 | Lens – Bodo/Glimt | 1757 : 1781 | 1.76 : 1.41 | 45 % | 24 % | 30 % | 61 % | 63 % | 41 % / 24 % / 35 % |
| Mi 09.12. 21:00 | Borussia Dortmund – Inter | 1880 : 1952 | 1.58 : 1.55 | 38 % | 25 % | 37 % | 61 % | 63 % | 38 % / 25 % / 37 % |
| Mi 09.12. 21:00 | VfB Stuttgart – Lille | 1796 : 1761 | 1.88 : 1.28 | 51 % | 24 % | 26 % | 61 % | 62 % | 53 % / 23 % / 24 % |
| Mi 09.12. 21:00 | PSV Eindhoven – Atletico Madrid | 1770 : 1901 | 1.40 : 1.77 | 30 % | 24 % | 46 % | 61 % | 63 % | 29 % / 23 % / 48 % |
| Mi 09.12. 21:00 | Lask Linz – Fenerbahçe | 1663 : 1786 | 1.44 : 1.75 | 31 % | 24 % | 44 % | 62 % | 64 % | 33 % / 26 % / 41 % |

<details><summary>Herleitung je Team</summary>

- **Villarreal**: Elo 1805 → 1823; Liga (football-data-xg, 14 Sp.): xG 1.81:1.21/Sp., Elo-Erwartung +0.16; Europapokal (5 Sp.): xG-Residuum -0.05/Sp.; xG-Korrektur +18 Elo; Tempo ×1.01
- **Sabah FA**: Elo 1567 → 1547; Europapokal (5 Sp.): xG-Residuum -0.68/Sp.; xG-Korrektur -19 Elo
- **Viking**: Elo 1709 → 1695; Liga (matchpulse, 29 Sp.): xG 2.11:1.17/Sp., Elo-Erwartung +1.08; Europapokal (5 Sp.): xG-Residuum -0.63/Sp.; xG-Korrektur -14 Elo; Tempo ×1.01
- **Feyenoord**: Elo 1691 → 1725; Liga (matchpulse, 15 Sp.): xG 2.52:1.16/Sp., Elo-Erwartung +0.70; Europapokal (5 Sp.): xG-Residuum +0.40/Sp.; xG-Korrektur +34 Elo; Tempo ×1.02
- **Manchester United**: Elo 1835 → 1819; Liga (football-data-xg, 13 Sp.): xG 1.68:2.04/Sp., Elo-Erwartung +0.04; Europapokal (5 Sp.): xG-Residuum +0.01/Sp.; xG-Korrektur -16 Elo; Tempo ×1.05
- **RB Leipzig**: Elo 1833 → 1849; Liga (matchpulse, 12 Sp.): xG 2.54:1.64/Sp., Elo-Erwartung +0.43; Europapokal (5 Sp.): xG-Residuum -0.11/Sp.; xG-Korrektur +16 Elo; Tempo ×1.03
- **Aston Villa**: Elo 1889 → 1875; Liga (football-data-xg, 13 Sp.): xG 1.44:1.68/Sp., Elo-Erwartung +0.24; Europapokal (5 Sp.): xG-Residuum +0.34/Sp.; xG-Korrektur -14 Elo; Tempo ×1.01
- **Paris Saint Germain**: Elo 1991 → 1996; Europapokal (5 Sp.): xG-Residuum +0.18/Sp.; xG-Korrektur +5 Elo
- **Bayern München**: Elo 2028 → 2036; Liga (matchpulse, 12 Sp.): xG 2.98:1.08/Sp., Elo-Erwartung +1.66; Europapokal (5 Sp.): xG-Residuum -0.08/Sp.; xG-Korrektur +8 Elo; Tempo ×1.03
- **Slavia Praha**: Elo 1750 → 1773; Europapokal (5 Sp.): xG-Residuum +0.80/Sp.; xG-Korrektur +23 Elo
- **Napoli**: Elo 1814 → 1811; Liga (football-data-xg, 13 Sp.): xG 1.76:1.16/Sp., Elo-Erwartung +0.37; Europapokal (5 Sp.): xG-Residuum -0.75/Sp.; xG-Korrektur -2 Elo; Tempo ×0.99
- **Club Brugge KV**: Elo 1812 → 1807; Liga (matchpulse, 13 Sp.): xG 2.41:1.11/Sp., Elo-Erwartung +1.20; Europapokal (5 Sp.): xG-Residuum -0.58/Sp.; xG-Korrektur -5 Elo; Tempo ×1.04
- **AS Roma**: Elo 1871 → 1889; Liga (football-data-xg, 13 Sp.): xG 2.51:1.30/Sp., Elo-Erwartung +0.72; Europapokal (5 Sp.): xG-Residuum -0.14/Sp.; xG-Korrektur +17 Elo; Tempo ×1.05
- **Sporting CP**: Elo 1854 → 1819; Liga (matchpulse, 13 Sp.): xG 1.63:0.96/Sp., Elo-Erwartung +1.54; Europapokal (5 Sp.): xG-Residuum +0.04/Sp.; xG-Korrektur -34 Elo; Tempo ×1.00
- **Barcelona**: Elo 2043 → 2063; Liga (football-data-xg, 15 Sp.): xG 3.17:1.03/Sp., Elo-Erwartung +1.64; Europapokal (5 Sp.): xG-Residuum -0.12/Sp.; xG-Korrektur +20 Elo; Tempo ×1.10
- **Manchester City**: Elo 1996 → 1989; Liga (football-data-xg, 13 Sp.): xG 1.88:1.20/Sp., Elo-Erwartung +0.88; Europapokal (5 Sp.): xG-Residuum +0.09/Sp.; xG-Korrektur -7 Elo; Tempo ×1.01
- **AEK Athens FC**: Elo 1695 → 1702; Liga (football-data-xg, 11 Sp.): xG 2.07:0.88/Sp., Elo-Erwartung +0.97; Europapokal (5 Sp.): xG-Residuum -0.07/Sp.; xG-Korrektur +7 Elo; Tempo ×1.02
- **Galatasaray**: Elo 1831 → 1814; Liga (matchpulse, 14 Sp.): xG 2.06:1.11/Sp., Elo-Erwartung +1.25; Europapokal (5 Sp.): xG-Residuum -0.33/Sp.; xG-Korrektur -17 Elo; Tempo ×1.03
- **Real Betis**: Elo 1832 → 1810; Liga (football-data-xg, 14 Sp.): xG 1.49:1.72/Sp., Elo-Erwartung +0.32; Europapokal (5 Sp.): xG-Residuum +0.05/Sp.; xG-Korrektur -22 Elo; Tempo ×1.02
- **Como**: Elo 1823 → 1836; Liga (football-data-xg, 13 Sp.): xG 1.61:1.21/Sp., Elo-Erwartung +0.43; Europapokal (5 Sp.): xG-Residuum +0.88/Sp.; xG-Korrektur +12 Elo; Tempo ×0.98
- **Slovan Bratislava**: Elo 1540 → 1516; Europapokal (5 Sp.): xG-Residuum -0.82/Sp.; xG-Korrektur -23 Elo
- **Shakhtar Donetsk**: Elo 1667 → 1689; Europapokal (5 Sp.): xG-Residuum +0.77/Sp.; xG-Korrektur +22 Elo
- **Liverpool**: Elo 1941 → 1947; Liga (football-data-xg, 13 Sp.): xG 1.88:1.17/Sp., Elo-Erwartung +0.55; Europapokal (5 Sp.): xG-Residuum -0.02/Sp.; xG-Korrektur +6 Elo; Tempo ×1.01
- **FC Porto**: Elo 1849 → 1830; Liga (matchpulse, 13 Sp.): xG 2.06:0.80/Sp., Elo-Erwartung +1.51; Europapokal (5 Sp.): xG-Residuum -0.57/Sp.; xG-Korrektur -19 Elo; Tempo ×1.03
- **Arsenal (England)**: Elo 2034 → 2017; Liga (football-data-xg, 13 Sp.): xG 1.73:0.91/Sp., Elo-Erwartung +1.12; Europapokal (5 Sp.): xG-Residuum -0.34/Sp.; xG-Korrektur -17 Elo; Tempo ×0.97
- **Real Madrid**: Elo 1995 → 2013; Liga (football-data-xg, 15 Sp.): xG 2.46:0.95/Sp., Elo-Erwartung +1.32; Europapokal (5 Sp.): xG-Residuum +0.69/Sp.; xG-Korrektur +18 Elo; Tempo ×1.04
- **Lens**: Elo 1765 → 1757; Liga (football-data-xg, 12 Sp.): xG 1.78:1.45/Sp., Elo-Erwartung +0.30; Europapokal (5 Sp.): xG-Residuum -0.54/Sp.; xG-Korrektur -7 Elo; Tempo ×1.00
- **Bodo/Glimt**: Elo 1788 → 1781; Liga (matchpulse, 29 Sp.): xG 2.41:1.00/Sp., Elo-Erwartung +1.60; Europapokal (5 Sp.): xG-Residuum +0.33/Sp.; xG-Korrektur -7 Elo; Tempo ×1.02
- **Borussia Dortmund**: Elo 1903 → 1880; Liga (matchpulse, 12 Sp.): xG 1.56:1.52/Sp., Elo-Erwartung +0.85; Europapokal (5 Sp.): xG-Residuum +0.47/Sp.; xG-Korrektur -24 Elo; Tempo ×0.97
- **Inter**: Elo 1950 → 1952; Liga (football-data-xg, 13 Sp.): xG 2.66:1.13/Sp., Elo-Erwartung +1.21; Europapokal (5 Sp.): xG-Residuum -0.73/Sp.; xG-Korrektur +2 Elo; Tempo ×1.05
- **VfB Stuttgart**: Elo 1803 → 1796; Liga (matchpulse, 12 Sp.): xG 2.02:2.16/Sp., Elo-Erwartung +0.25; Europapokal (5 Sp.): xG-Residuum +0.51/Sp.; xG-Korrektur -7 Elo; Tempo ×1.03
- **Lille**: Elo 1770 → 1761; Liga (football-data-xg, 12 Sp.): xG 1.27:1.39/Sp., Elo-Erwartung +0.33; Europapokal (5 Sp.): xG-Residuum +0.51/Sp.; xG-Korrektur -9 Elo; Tempo ×0.96
- **PSV Eindhoven**: Elo 1792 → 1770; Liga (matchpulse, 15 Sp.): xG 2.29:1.39/Sp., Elo-Erwartung +1.33; Europapokal (5 Sp.): xG-Residuum -0.28/Sp.; xG-Korrektur -22 Elo; Tempo ×1.02
- **Atletico Madrid**: Elo 1909 → 1901; Liga (football-data-xg, 15 Sp.): xG 1.76:1.16/Sp., Elo-Erwartung +0.78; Europapokal (5 Sp.): xG-Residuum +0.00/Sp.; xG-Korrektur -8 Elo; Tempo ×1.00
- **Lask Linz**: Elo 1643 → 1663; Liga (matchpulse, 15 Sp.): xG 2.10:1.16/Sp., Elo-Erwartung +0.64; Europapokal (5 Sp.): xG-Residuum +0.49/Sp.; xG-Korrektur +20 Elo; Tempo ×1.00
- **Fenerbahçe**: Elo 1786 → 1786; Liga (matchpulse, 14 Sp.): xG 2.12:1.27/Sp., Elo-Erwartung +0.96; Europapokal (5 Sp.): xG-Residuum +0.28/Sp.; xG-Korrektur -0 Elo; Tempo ×1.04

</details>

## Schattentest (gespeicherte Vorhersagen vor Anstoß)
- 142 Spiele ausgewertet, Log-Loss 1X2 Modell 0.956
- Gegen Pinnacle (142 Spiele): Modell 0.956 vs. Pinnacle 0.934 (kleiner = besser)
- Value-Wetten: 208, Ergebnis +1.64 Einheiten, ROI +0.8 %
- Kleine Stichproben schwanken stark – erst ab ~150 Spielen aussagekräftig.

## Methode (Kurzfassung)
Elo-Stärke (ClubElo, solange gesperrt eigene Fortschreibung ab letztem ClubElo-Stand) → Tormatrix (Poisson, Dixon-Coles). Torniveau, Steigung und Heimvorteil (getrennt für Heim-Favorit und Heim-Außenseiter) per Maximum Likelihood an Europapokal-Hauptrunden mit Vor-Spiel-Elo geschätzt, Qualifikation ausgeschlossen. xG-Korrektur: 50% des Residuums (xG-Differenz minus Elo-Erwartung) × n/(n+10), max. ±100 Elo. Tempo aus Liga-xG verschiebt nur Über/Unter. Annahmen (Prior, Anteile) sind im Code als Konstanten markiert und werden über den Schattentest überprüft.
