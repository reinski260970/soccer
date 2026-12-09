# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 09.12.2026 20:21 (Wien), Spiele 09.12. bis 11.12.2026

## Datenbasis
- Elo: ClubElo live (589 Teams zugeordnet)
- Ergebnisbasis: 40852 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1158 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-185 Elo, 2 Sp.), Gibraltar (-350 Elo, 50 Sp.), Hungary (-120 Elo, 4 Sp.), Iceland (-115 Elo, 4 Sp.), San-Marino (-470 Elo, 28 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 888 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.39 Tore je Team bei Gleichstand, Steigung 0.838 (fest an ClubElo-Siegerwartung, 172 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 52 Elo, Heimteam Außenseiter 80 Elo (reiner Fit 50 / 85, Tore 1.40; Richtung Prior geschrumpft)
- xG: Liga-xG für 60 Teams, Europapokal-xG aus 249 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 288 | 3.56 | 2.99 | ×1.125 | 51 % |
| Conference League | 321 | 2.63 | 2.98 | ×0.920 | 48 % |
| Europa League | 279 | 2.79 | 2.94 | ×0.967 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 433 | 66.1 % | 62.2 % |
| Heimteam Außenseiter | 452 | 32.1 % | 30.7 % |

## Value-Kandidaten (Bet365)
| Anstoß | Spiel | Markt | Modell | Pinnacle | Quote | Edge |
|---|---|---|---|---|---|---|
| Do 10.12. 18:45 | Hapoel Beer Sheva – Juventus | 1 | 20 % | 10 % | 10.00 | +99.8 % |
| Do 10.12. 18:45 | Getafe – Inter Club d'Escaldes | 2 | 12 % | 6 % | 13.00 | +61.8 % |
| Do 10.12. 18:45 | KuPS – CSKA Sofia | 1 | 36 % | 23 % | 4.33 | +56.4 % |
| Do 10.12. 18:45 | Ararat-Armenia – NEC Nijmegen | 1 | 25 % | 15 % | 6.00 | +48.0 % |
| Do 10.12. 18:45 | Getafe – Inter Club d'Escaldes | X | 21 % | 13 % | 7.00 | +45.9 % |
| Do 10.12. 18:45 | Hapoel Beer Sheva – Juventus | X | 25 % | 14 % | 5.75 | +41.9 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | 2 | 20 % | 15 % | 7.00 | +41.7 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | 2 | 21 % | 13 % | 6.50 | +34.6 % |
| Do 10.12. 18:45 | Ararat-Armenia – NEC Nijmegen | X | 26 % | 17 % | 5.25 | +34.4 % |
| Do 10.12. 18:45 | Anderlecht – 1899 Hoffenheim | U2.5 | 51 % | 37 % | 2.62 | +33.0 % |
| Do 10.12. 21:00 | Bayer Leverkusen – Beşiktaş | U2.5 | 44 % | 32 % | 3.00 | +32.8 % |
| Do 10.12. 18:45 | Celje – Olympiakos Piraeus | 1 | 21 % | 16 % | 6.00 | +27.8 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | X | 24 % | 18 % | 5.25 | +27.7 % |
| Do 10.12. 21:00 | Levski Sofia – Lillestrom | 2 | 27 % | 20 % | 4.75 | +26.9 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | U2.5 | 50 % | 38 % | 2.50 | +25.1 % |
| Mi 09.12. 21:00 | PSV Eindhoven – Atletico Madrid | 1 | 30 % | 22 % | 4.10 | +24.5 % |
| Do 10.12. 21:00 | St. Truiden – Ajax | U2.5 | 52 % | 37 % | 2.40 | +24.5 % |
| Do 10.12. 21:00 | Bournemouth – Plzen | U2.5 | 39 % | 31 % | 3.20 | +24.2 % |
| Do 10.12. 21:00 | St. Truiden – Ajax | 1 | 35 % | 27 % | 3.50 | +23.5 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | U2.5 | 47 % | 36 % | 2.62 | +23.4 % |
| Do 10.12. 18:45 | Trabzonspor – FK Jablonec | 2 | 18 % | 16 % | 7.00 | +23.0 % |
| Do 10.12. 21:00 | FC Thun – Gent | 1 | 33 % | 26 % | 3.70 | +20.9 % |
| Do 10.12. 18:45 | Omonia Nicosia – Celtic | 1 | 39 % | 31 % | 3.10 | +20.6 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | X | 25 % | 20 % | 4.75 | +18.5 % |
| Do 10.12. 21:00 | Aarhus – Twente | U2.5 | 53 % | 42 % | 2.25 | +18.2 % |
| Do 10.12. 21:00 | Red Bull Salzburg – Sparta Praha | U2.5 | 47 % | 38 % | 2.50 | +17.3 % |
| Do 10.12. 21:00 | Brighton – Monaco | U2.5 | 50 % | 40 % | 2.35 | +16.9 % |
| Do 10.12. 21:00 | Egnatia Rrogozhinë – Kauno Žalgiris | 2 | 25 % | 21 % | 4.75 | +16.5 % |
| Do 10.12. 18:45 | FC Copenhagen – FC Lugano | U2.5 | 54 % | 43 % | 2.15 | +15.4 % |
| Do 10.12. 21:00 | Lech Poznan – Ferencvarosi TC | 1 | 41 % | 34 % | 2.80 | +15.1 % |
| Do 10.12. 21:00 | FC Thun – Gent | U2.5 | 54 % | 44 % | 2.10 | +14.3 % |
| Do 10.12. 18:45 | Lincoln Red Imps FC – FC Midtjylland | U2.5 | 42 % | 35 % | 2.70 | +14.2 % |
| Do 10.12. 16:30 | Kairat Almaty – Universitatea Craiova | 2 | 48 % | 40 % | 2.38 | +14.2 % |
| Do 10.12. 18:45 | Trabzonspor – FK Jablonec | U2.5 | 47 % | 37 % | 2.40 | +13.8 % |
| Do 10.12. 21:00 | Real Sociedad – Torreense | U2.5 | 32 % | 27 % | 3.50 | +13.6 % |
| Do 10.12. 21:00 | Brighton – Monaco | X | 24 % | 21 % | 4.75 | +13.4 % |
| Do 10.12. 18:45 | Jagiellonia – Crystal Palace | 1 | 25 % | 21 % | 4.50 | +12.5 % |
| Do 10.12. 21:00 | Benfica – OFI | U2.5 | 28 % | 24 % | 4.00 | +11.7 % |
| Do 10.12. 18:45 | Jagiellonia – Crystal Palace | U2.5 | 47 % | 39 % | 2.38 | +11.5 % |
| Do 10.12. 18:45 | Riga – Atalanta | U2.5 | 46 % | 40 % | 2.40 | +11.4 % |
| Do 10.12. 21:00 | Bournemouth – Plzen | X | 17 % | 14 % | 6.50 | +10.8 % |
| Do 10.12. 18:45 | Omonia Nicosia – Celtic | U2.5 | 48 % | 40 % | 2.30 | +10.7 % |
| Mi 09.12. 21:00 | Lens – Bodo/Glimt | 1 | 46 % | 40 % | 2.38 | +10.6 % |
| Do 10.12. 18:45 | Anderlecht – 1899 Hoffenheim | 1 | 42 % | 36 % | 2.60 | +10.2 % |
| Do 10.12. 18:45 | KuPS – CSKA Sofia | U2.5 | 53 % | 45 % | 2.08 | +10.0 % |
| Do 10.12. 21:00 | Aarhus – Twente | 1 | 31 % | 26 % | 3.50 | +9.8 % |
| Do 10.12. 21:00 | Bayer Leverkusen – Beşiktaş | X | 22 % | 19 % | 5.00 | +9.8 % |
| Do 10.12. 18:45 | Brann – SC Braga | U2.5 | 52 % | 44 % | 2.10 | +9.5 % |
| Do 10.12. 18:45 | Brann – SC Braga | 1 | 26 % | 23 % | 4.20 | +8.8 % |
| Do 10.12. 21:00 | HNK Hajduk Split – FC Nordsjaelland | U2.5 | 52 % | 46 % | 2.08 | +8.4 % |
| Mi 09.12. 21:00 | Borussia Dortmund – Inter | 1 | 39 % | 34 % | 2.75 | +7.6 % |
| Do 10.12. 18:45 | FC Copenhagen – FC Lugano | 2 | 28 % | 23 % | 3.90 | +7.4 % |
| Do 10.12. 18:45 | Rennes – Dinamo Zagreb | U2.5 | 46 % | 41 % | 2.30 | +6.4 % |
| Do 10.12. 18:45 | Celje – Olympiakos Piraeus | X | 24 % | 22 % | 4.33 | +5.8 % |
| Do 10.12. 21:00 | FC Thun – Gent | X | 28 % | 25 % | 3.75 | +5.8 % |
| Mi 09.12. 21:00 | Lens – Bodo/Glimt | U2.5 | 38 % | 35 % | 2.75 | +5.3 % |
| Do 10.12. 18:45 | Trabzonspor – FK Jablonec | X | 23 % | 18 % | 4.50 | +5.1 % |
| Mi 09.12. 21:00 | VfB Stuttgart – Lille | U2.5 | 38 % | 35 % | 2.75 | +5.1 % |

Prüfen (Modell weicht stark vom Markt ab – meist fehlt Info zu Kader/Rotation):
- Hapoel Beer Sheva – Juventus: U2.5 Modell 49 % vs. Pinnacle 33 %
- Ararat-Armenia – NEC Nijmegen: U2.5 Modell 48 % vs. Pinnacle 31 %

## Champions League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Mi 09.12. 21:00 | Liverpool – FC Porto | 1940 : 1831 | 2.23 : 1.14 | 62 % | 20 % | 18 % | 65 % | 61 % | 62 % / 21 % / 17 % |
| Mi 09.12. 21:00 | Arsenal – Real Madrid | 2013 : 2009 | 1.76 : 1.39 | 46 % | 24 % | 30 % | 61 % | 63 % | 43 % / 25 % / 33 % |
| Mi 09.12. 21:00 | Lens – Bodo/Glimt | 1762 : 1783 | 1.79 : 1.39 | 46 % | 24 % | 29 % | 62 % | 63 % | 40 % / 25 % / 35 % |
| Mi 09.12. 21:00 | Borussia Dortmund – Inter | 1880 : 1950 | 1.61 : 1.55 | 39 % | 25 % | 36 % | 61 % | 64 % | 34 % / 26 % / 40 % |
| Mi 09.12. 21:00 | VfB Stuttgart – Lille | 1796 : 1769 | 1.85 : 1.34 | 49 % | 24 % | 27 % | 62 % | 63 % | 47 % / 25 % / 28 % |
| Mi 09.12. 21:00 | PSV Eindhoven – Atletico Madrid | 1771 : 1905 | 1.42 : 1.78 | 30 % | 24 % | 46 % | 62 % | 64 % | 22 % / 24 % / 54 % |
| Mi 09.12. 21:00 | Lask Linz – Fenerbahçe | 1664 : 1787 | 1.46 : 1.75 | 32 % | 24 % | 44 % | 62 % | 64 % | 33 % / 25 % / 42 % |

<details><summary>Herleitung je Team</summary>

- **Liverpool**: Elo 1940 → 1940; Liga (football-data-xg, 14 Sp.): xG 1.79:1.29/Sp., Elo-Erwartung +0.52; Europapokal (5 Sp.): xG-Residuum -0.00/Sp.; xG-Korrektur -1 Elo; Tempo ×1.01
- **FC Porto**: Elo 1849 → 1831; Liga (matchpulse, 13 Sp.): xG 2.06:0.80/Sp., Elo-Erwartung +1.48; Europapokal (5 Sp.): xG-Residuum -0.57/Sp.; xG-Korrektur -18 Elo; Tempo ×1.03
- **Arsenal (England)**: Elo 2034 → 2013; Liga (football-data-xg, 14 Sp.): xG 1.67:0.95/Sp., Elo-Erwartung +1.09; Europapokal (5 Sp.): xG-Residuum -0.32/Sp.; xG-Korrektur -20 Elo; Tempo ×0.97
- **Real Madrid**: Elo 1995 → 2009; Liga (football-data-xg, 16 Sp.): xG 2.35:0.96/Sp., Elo-Erwartung +1.29; Europapokal (5 Sp.): xG-Residuum +0.70/Sp.; xG-Korrektur +14 Elo; Tempo ×1.03
- **Lens**: Elo 1765 → 1762; Liga (football-data-xg, 13 Sp.): xG 1.81:1.37/Sp., Elo-Erwartung +0.27; Europapokal (5 Sp.): xG-Residuum -0.56/Sp.; xG-Korrektur -2 Elo; Tempo ×1.00
- **Bodo/Glimt**: Elo 1788 → 1783; Liga (matchpulse, 29 Sp.): xG 2.41:1.00/Sp., Elo-Erwartung +1.57; Europapokal (5 Sp.): xG-Residuum +0.32/Sp.; xG-Korrektur -6 Elo; Tempo ×1.02
- **Borussia Dortmund**: Elo 1902 → 1880; Liga (matchpulse, 12 Sp.): xG 1.56:1.52/Sp., Elo-Erwartung +0.83; Europapokal (5 Sp.): xG-Residuum +0.51/Sp.; xG-Korrektur -22 Elo; Tempo ×0.97
- **Inter**: Elo 1950 → 1950; Liga (football-data-xg, 14 Sp.): xG 2.65:1.22/Sp., Elo-Erwartung +1.18; Europapokal (5 Sp.): xG-Residuum -0.71/Sp.; xG-Korrektur -0 Elo; Tempo ×1.06
- **VfB Stuttgart**: Elo 1801 → 1796; Liga (matchpulse, 12 Sp.): xG 2.02:2.16/Sp., Elo-Erwartung +0.23; Europapokal (5 Sp.): xG-Residuum +0.54/Sp.; xG-Korrektur -6 Elo; Tempo ×1.03
- **Lille**: Elo 1770 → 1769; Liga (football-data-xg, 13 Sp.): xG 1.49:1.39/Sp., Elo-Erwartung +0.30; Europapokal (5 Sp.): xG-Residuum +0.48/Sp.; xG-Korrektur -1 Elo; Tempo ×0.98
- **PSV Eindhoven**: Elo 1791 → 1771; Liga (matchpulse, 15 Sp.): xG 2.29:1.39/Sp., Elo-Erwartung +1.30; Europapokal (5 Sp.): xG-Residuum -0.25/Sp.; xG-Korrektur -21 Elo; Tempo ×1.02
- **Atletico Madrid**: Elo 1909 → 1905; Liga (football-data-xg, 16 Sp.): xG 1.86:1.21/Sp., Elo-Erwartung +0.76; Europapokal (5 Sp.): xG-Residuum -0.02/Sp.; xG-Korrektur -5 Elo; Tempo ×1.01
- **Lask Linz**: Elo 1643 → 1664; Liga (matchpulse, 15 Sp.): xG 2.10:1.16/Sp., Elo-Erwartung +0.62; Europapokal (5 Sp.): xG-Residuum +0.47/Sp.; xG-Korrektur +21 Elo; Tempo ×1.00
- **Fenerbahçe**: Elo 1786 → 1787; Liga (matchpulse, 14 Sp.): xG 2.12:1.27/Sp., Elo-Erwartung +0.94; Europapokal (5 Sp.): xG-Residuum +0.32/Sp.; xG-Korrektur +1 Elo; Tempo ×1.04

</details>

## Europa League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Do 10.12. 18:45 | Marseille – Celta Vigo | 1749 : 1751 | 1.62 : 1.17 | 47 % | 26 % | 27 % | 53 % | 56 % | 43 % / 26 % / 31 % |
| Do 10.12. 18:45 | Rennes – Dinamo Zagreb | 1718 : 1667 | 1.71 : 1.11 | 51 % | 25 % | 24 % | 54 % | 56 % | 55 % / 24 % / 22 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | 1708 : 1624 | 1.78 : 1.01 | 55 % | 24 % | 21 % | 53 % | 53 % | 68 % / 18 % / 13 % |
| Do 10.12. 18:45 | Jagiellonia – Crystal Palace | 1591 : 1766 | 1.13 : 1.68 | 25 % | 25 % | 50 % | 53 % | 56 % | 21 % / 23 % / 56 % |
| Do 10.12. 18:45 | Anderlecht – 1899 Hoffenheim | 1702 : 1736 | 1.45 : 1.19 | 42 % | 27 % | 30 % | 49 % | 54 % | 36 % / 25 % / 38 % |
| Do 10.12. 18:45 | Hapoel Beer Sheva – Juventus | 1614 : 1838 | 0.96 : 1.74 | 20 % | 25 % | 55 % | 51 % | 51 % | 10 % / 14 % / 76 % |
| Do 10.12. 18:45 | Omonia Nicosia – Celtic | 1615 : 1678 | 1.42 : 1.33 | 39 % | 27 % | 34 % | 52 % | 56 % | 31 % / 26 % / 43 % |
| Do 10.12. 18:45 | Ararat-Armenia – NEC Nijmegen | 1432 : 1610 | 1.10 : 1.65 | 25 % | 26 % | 50 % | 52 % | 54 % | 15 % / 17 % / 68 % |
| Do 10.12. 18:45 | Celje – Olympiakos Piraeus | 1533 : 1743 | 1.03 : 1.77 | 21 % | 24 % | 54 % | 53 % | 54 % | 16 % / 22 % / 63 % |
| Do 10.12. 21:00 | Bournemouth – Plzen | 1904 : 1680 | 2.40 : 0.76 | 73 % | 17 % | 10 % | 61 % | 49 % | 77 % / 14 % / 9 % |
| Do 10.12. 21:00 | Lyon – Union St. Gilloise | 1757 : 1821 | 1.36 : 1.27 | 38 % | 27 % | 34 % | 49 % | 54 % | 41 % / 28 % / 32 % |
| Do 10.12. 21:00 | Bayer Leverkusen – Beşiktaş | 1890 : 1756 | 2.00 : 0.92 | 62 % | 22 % | 16 % | 56 % | 52 % | 64 % / 19 % / 16 % |
| Do 10.12. 21:00 | Benfica – OFI | 1849 : 1502 | 3.15 : 0.59 | 86 % | 10 % | 4 % | 72 % | 43 % | 84 % / 10 % / 6 % |
| Do 10.12. 21:00 | Lech Poznan – Ferencvarosi TC | 1647 : 1692 | 1.44 : 1.24 | 41 % | 27 % | 32 % | 50 % | 55 % | 34 % / 27 % / 39 % |
| Do 10.12. 21:00 | AC Milan – Sunderland | 1833 : 1739 | 1.81 : 0.98 | 56 % | 24 % | 20 % | 53 % | 53 % | 55 % / 24 % / 20 % |
| Do 10.12. 21:00 | Real Sociedad – Torreense | 1738 : 1441 | 2.83 : 0.65 | 82 % | 13 % | 6 % | 68 % | 45 % | 85 % / 10 % / 5 % |
| Do 10.12. 21:00 | Red Bull Salzburg – Sparta Praha | 1682 : 1629 | 1.70 : 1.10 | 51 % | 25 % | 24 % | 53 % | 55 % | 48 % / 24 % / 28 % |
| Do 10.12. 21:00 | Levski Sofia – Lillestrom | 1567 : 1539 | 1.57 : 1.13 | 47 % | 26 % | 27 % | 51 % | 54 % | 56 % / 25 % / 20 % |

<details><summary>Herleitung je Team</summary>

- **Marseille**: Elo 1778 → 1749; Liga (football-data-xg, 13 Sp.): xG 1.75:2.16/Sp., Elo-Erwartung +0.36; Europapokal (4 Sp.): xG-Residuum +0.17/Sp.; xG-Korrektur -29 Elo; Tempo ×1.05
- **Celta Vigo**: Elo 1730 → 1751; Europapokal (5 Sp.): xG-Residuum +0.74/Sp.; xG-Korrektur +21 Elo
- **Rennes**: Elo 1733 → 1718; Liga (football-data-xg, 13 Sp.): xG 1.94:2.05/Sp., Elo-Erwartung +0.09; Europapokal (4 Sp.): xG-Residuum -0.55/Sp.; xG-Korrektur -15 Elo; Tempo ×1.06
- **Dinamo Zagreb**: Elo 1655 → 1667; Europapokal (4 Sp.): xG-Residuum +0.50/Sp.; xG-Korrektur +12 Elo
- **AZ Alkmaar**: Elo 1687 → 1708; Liga (matchpulse, 15 Sp.): xG 2.20:1.21/Sp., Elo-Erwartung +0.65; Europapokal (5 Sp.): xG-Residuum +0.46/Sp.; xG-Korrektur +21 Elo; Tempo ×1.00
- **Sturm Graz**: Elo 1631 → 1624; Liga (matchpulse, 15 Sp.): xG 1.72:1.40/Sp., Elo-Erwartung +0.54; Europapokal (4 Sp.): xG-Residuum +0.31/Sp.; xG-Korrektur -6 Elo; Tempo ×0.99
- **Jagiellonia**: Elo 1595 → 1591; Liga (matchpulse, 15 Sp.): xG 1.71:1.53/Sp., Elo-Erwartung +0.25; Europapokal (5 Sp.): xG-Residuum -0.06/Sp.; xG-Korrektur -4 Elo; Tempo ×1.01
- **Crystal Palace**: Elo 1790 → 1766; Liga (football-data-xg, 14 Sp.): xG 1.32:2.07/Sp., Elo-Erwartung -0.20; Europapokal (4 Sp.): xG-Residuum +0.01/Sp.; xG-Korrektur -24 Elo; Tempo ×1.03
- **Anderlecht**: Elo 1683 → 1702; Liga (matchpulse, 13 Sp.): xG 1.70:0.96/Sp., Elo-Erwartung +0.39; Europapokal (5 Sp.): xG-Residuum +0.35/Sp.; xG-Korrektur +19 Elo; Tempo ×0.97
- **1899 Hoffenheim**: Elo 1725 → 1736; Liga (matchpulse, 12 Sp.): xG 1.78:1.59/Sp., Elo-Erwartung -0.05; Europapokal (4 Sp.): xG-Residuum +0.10/Sp.; xG-Korrektur +11 Elo; Tempo ×0.99
- **Hapoel Beer Sheva**: Elo 1630 → 1614; Europapokal (4 Sp.): xG-Residuum -0.66/Sp.; xG-Korrektur -16 Elo
- **Juventus**: Elo 1836 → 1838; Liga (football-data-xg, 14 Sp.): xG 1.43:0.77/Sp., Elo-Erwartung +0.48; Europapokal (4 Sp.): xG-Residuum -0.51/Sp.; xG-Korrektur +1 Elo; Tempo ×0.92
- **Omonia Nicosia**: Elo 1636 → 1615; Europapokal (5 Sp.): xG-Residuum -0.74/Sp.; xG-Korrektur -21 Elo
- **Celtic**: Elo 1658 → 1678; Liga (matchpulse, 17 Sp.): xG 2.73:1.12/Sp., Elo-Erwartung +1.17; Europapokal (4 Sp.): xG-Residuum -0.08/Sp.; xG-Korrektur +20 Elo; Tempo ×1.04
- **Ararat-Armenia**: Elo 1439 → 1432; Europapokal (4 Sp.): xG-Residuum -0.28/Sp.; xG-Korrektur -7 Elo
- **NEC Nijmegen**: Elo 1611 → 1610; Liga (matchpulse, 15 Sp.): xG 1.68:1.67/Sp., Elo-Erwartung +0.19; Europapokal (4 Sp.): xG-Residuum +0.66/Sp.; xG-Korrektur -0 Elo; Tempo ×1.00
- **Celje**: Elo 1534 → 1533; Europapokal (5 Sp.): xG-Residuum -0.05/Sp.; xG-Korrektur -2 Elo
- **Olympiakos Piraeus**: Elo 1743 → 1743; Liga (football-data-xg, 12 Sp.): xG 1.86:0.87/Sp., Elo-Erwartung +1.24; Europapokal (5 Sp.): xG-Residuum +0.61/Sp.; xG-Korrektur +0 Elo; Tempo ×1.01
- **Bournemouth**: Elo 1886 → 1904; Liga (football-data-xg, 14 Sp.): xG 1.83:1.21/Sp., Elo-Erwartung +0.20; Europapokal (4 Sp.): xG-Residuum -0.03/Sp.; xG-Korrektur +17 Elo; Tempo ×1.01
- **Plzen**: Elo 1653 → 1680; Europapokal (4 Sp.): xG-Residuum +1.12/Sp.; xG-Korrektur +28 Elo
- **Lyon**: Elo 1777 → 1757; Liga (football-data-xg, 13 Sp.): xG 1.42:1.30/Sp., Elo-Erwartung +0.35; Europapokal (5 Sp.): xG-Residuum -0.72/Sp.; xG-Korrektur -20 Elo; Tempo ×0.97
- **Union St. Gilloise**: Elo 1828 → 1821; Liga (matchpulse, 13 Sp.): xG 1.95:0.93/Sp., Elo-Erwartung +1.28; Europapokal (4 Sp.): xG-Residuum +0.32/Sp.; xG-Korrektur -7 Elo; Tempo ×0.99
- **Bayer Leverkusen**: Elo 1877 → 1890; Liga (matchpulse, 12 Sp.): xG 2.29:1.50/Sp., Elo-Erwartung +0.68; Europapokal (5 Sp.): xG-Residuum +0.53/Sp.; xG-Korrektur +13 Elo; Tempo ×1.01
- **Beşiktaş**: Elo 1718 → 1756; Liga (matchpulse, 14 Sp.): xG 2.05:0.82/Sp., Elo-Erwartung +0.53; Europapokal (4 Sp.): xG-Residuum +0.63/Sp.; xG-Korrektur +38 Elo; Tempo ×1.00
- **Benfica**: Elo 1860 → 1849; Liga (matchpulse, 13 Sp.): xG 2.21:0.83/Sp., Elo-Erwartung +1.56; Europapokal (5 Sp.): xG-Residuum -0.25/Sp.; xG-Korrektur -11 Elo; Tempo ×1.04
- **OFI**: Elo 1500 → 1502; Liga (football-data-xg, 13 Sp.): xG 1.25:1.22/Sp., Elo-Erwartung -0.06; Europapokal (4 Sp.): xG-Residuum -0.11/Sp.; xG-Korrektur +3 Elo; Tempo ×0.99
- **Lech Poznan**: Elo 1668 → 1647; Liga (matchpulse, 15 Sp.): xG 1.76:1.17/Sp., Elo-Erwartung +0.69; Europapokal (4 Sp.): xG-Residuum -1.42/Sp.; xG-Korrektur -21 Elo; Tempo ×0.99
- **Ferencvarosi TC**: Elo 1673 → 1692; Europapokal (4 Sp.): xG-Residuum +0.75/Sp.; xG-Korrektur +18 Elo
- **AC Milan**: Elo 1839 → 1833; Liga (football-data-xg, 14 Sp.): xG 1.70:1.18/Sp., Elo-Erwartung +0.49; Europapokal (5 Sp.): xG-Residuum -0.45/Sp.; xG-Korrektur -6 Elo; Tempo ×0.98
- **Sunderland**: Elo 1730 → 1739; Liga (football-data-xg, 14 Sp.): xG 1.31:1.63/Sp., Elo-Erwartung -0.56; Europapokal (5 Sp.): xG-Residuum -0.01/Sp.; xG-Korrektur +10 Elo; Tempo ×1.00
- **Real Sociedad**: Elo 1760 → 1738; Liga (football-data-xg, 16 Sp.): xG 1.43:1.76/Sp., Elo-Erwartung +0.04; Europapokal (4 Sp.): xG-Residuum -0.45/Sp.; xG-Korrektur -22 Elo; Tempo ×1.02
- **Torreense**: Elo 1448 → 1441; Europapokal (4 Sp.): xG-Residuum -0.31/Sp.; xG-Korrektur -8 Elo
- **Red Bull Salzburg**: Elo 1660 → 1682; Liga (matchpulse, 15 Sp.): xG 2.55:1.14/Sp., Elo-Erwartung +0.72; Europapokal (4 Sp.): xG-Residuum -0.79/Sp.; xG-Korrektur +21 Elo; Tempo ×1.03
- **Sparta Praha**: Elo 1633 → 1629; Europapokal (4 Sp.): xG-Residuum -0.16/Sp.; xG-Korrektur -4 Elo
- **Levski Sofia**: Elo 1578 → 1567; Europapokal (4 Sp.): xG-Residuum -0.45/Sp.; xG-Korrektur -11 Elo
- **Lillestrom**: Elo 1532 → 1539; Liga (matchpulse, 29 Sp.): xG 1.52:1.51/Sp., Elo-Erwartung -0.01; Europapokal (4 Sp.): xG-Residuum +0.71/Sp.; xG-Korrektur +7 Elo; Tempo ×0.98

</details>

## Conference League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Do 10.12. 16:30 | Kairat Almaty – Universitatea Craiova | 1438 : 1608 | 1.06 : 1.55 | 25 % | 27 % | 48 % | 48 % | 52 % | 30 % / 30 % / 40 % |
| Do 10.12. 18:45 | SC Freiburg – Panathinaikos | 1810 : 1721 | 1.70 : 0.94 | 55 % | 25 % | 20 % | 49 % | 50 % | 53 % / 25 % / 22 % |
| Do 10.12. 18:45 | Brann – SC Braga | 1555 : 1721 | 1.06 : 1.52 | 26 % | 27 % | 47 % | 48 % | 52 % | 23 % / 25 % / 52 % |
| Do 10.12. 18:45 | FC Copenhagen – FC Lugano | 1655 : 1637 | 1.45 : 1.08 | 45 % | 28 % | 28 % | 46 % | 51 % | 52 % / 25 % / 23 % |
| Do 10.12. 18:45 | Getafe – Inter Club d'Escaldes | 1622 : 1438 | 2.04 : 0.76 | 67 % | 21 % | 12 % | 53 % | 47 % | 81 % / 13 % / 6 % |
| Do 10.12. 18:45 | Lincoln Red Imps FC – FC Midtjylland | 1327 : 1686 | 0.71 : 2.29 | 10 % | 18 % | 73 % | 58 % | 46 % | 12 % / 18 % / 70 % |
| Do 10.12. 18:45 | Trabzonspor – FK Jablonec | 1714 : 1597 | 1.86 : 0.92 | 59 % | 23 % | 18 % | 53 % | 51 % | 66 % / 18 % / 16 % |
| Do 10.12. 18:45 | KuPS – CSKA Sofia | 1468 : 1548 | 1.28 : 1.28 | 36 % | 28 % | 36 % | 47 % | 53 % | 23 % / 25 % / 52 % |
| Do 10.12. 18:45 | FC Iberia 1999 – FK Crvena Zvezda | 1392 : 1684 | 0.82 : 1.99 | 14 % | 22 % | 64 % | 53 % | 49 % | 16 % / 22 % / 62 % |
| Do 10.12. 18:45 | Riga – Atalanta | 1492 : 1767 | 0.87 : 1.96 | 15 % | 22 % | 62 % | 54 % | 50 % | 18 % / 23 % / 59 % |
| Do 10.12. 21:00 | Brighton – Monaco | 1900 : 1780 | 1.81 : 0.88 | 59 % | 24 % | 17 % | 50 % | 49 % | 63 % / 21 % / 16 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | 1564 : 1476 | 1.72 : 0.95 | 55 % | 25 % | 20 % | 50 % | 51 % | 65 % / 20 % / 15 % |
| Do 10.12. 21:00 | Aarhus – Twente | 1610 : 1728 | 1.18 : 1.39 | 31 % | 28 % | 41 % | 47 % | 53 % | 26 % / 26 % / 48 % |
| Do 10.12. 21:00 | HNK Hajduk Split – FC Nordsjaelland | 1600 : 1641 | 1.40 : 1.19 | 41 % | 28 % | 31 % | 48 % | 53 % | 41 % / 28 % / 31 % |
| Do 10.12. 21:00 | St. Truiden – Ajax | 1637 : 1725 | 1.28 : 1.32 | 35 % | 28 % | 37 % | 48 % | 54 % | 27 % / 25 % / 48 % |
| Do 10.12. 21:00 | FC Thun – Gent | 1530 : 1636 | 1.18 : 1.32 | 33 % | 28 % | 39 % | 46 % | 51 % | 26 % / 25 % / 49 % |
| Do 10.12. 21:00 | Mjallby AIF – Pafos | 1502 : 1556 | 1.35 : 1.21 | 39 % | 28 % | 33 % | 47 % | 53 % | 38 % / 28 % / 34 % |
| Do 10.12. 21:00 | Egnatia Rrogozhinë – Kauno Žalgiris | 1445 : 1399 | 1.57 : 1.04 | 49 % | 26 % | 25 % | 48 % | 52 % | 54 % / 25 % / 21 % |

<details><summary>Herleitung je Team</summary>

- **Kairat Almaty**: Elo 1444 → 1438; Europapokal (4 Sp.): xG-Residuum -0.26/Sp.; xG-Korrektur -6 Elo
- **Universitatea Craiova**: Elo 1609 → 1608; Europapokal (4 Sp.): xG-Residuum -0.03/Sp.; xG-Korrektur -1 Elo
- **SC Freiburg**: Elo 1798 → 1810; Liga (matchpulse, 12 Sp.): xG 1.73:1.16/Sp., Elo-Erwartung +0.21; Europapokal (4 Sp.): xG-Residuum -0.19/Sp.; xG-Korrektur +12 Elo; Tempo ×0.95
- **Panathinaikos**: Elo 1682 → 1721; Liga (football-data-xg, 13 Sp.): xG 2.24:0.68/Sp., Elo-Erwartung +0.86; Europapokal (4 Sp.): xG-Residuum +0.83/Sp.; xG-Korrektur +39 Elo; Tempo ×1.03
- **Brann**: Elo 1569 → 1555; Liga (matchpulse, 29 Sp.): xG 1.65:1.69/Sp., Elo-Erwartung +0.21; Europapokal (4 Sp.): xG-Residuum +0.04/Sp.; xG-Korrektur -14 Elo; Tempo ×1.01
- **SC Braga**: Elo 1713 → 1721; Liga (matchpulse, 13 Sp.): xG 1.56:0.77/Sp., Elo-Erwartung +0.62; Europapokal (4 Sp.): xG-Residuum +0.14/Sp.; xG-Korrektur +9 Elo; Tempo ×0.98
- **FC Copenhagen**: Elo 1670 → 1655; Liga (matchpulse, 17 Sp.): xG 1.52:1.10/Sp., Elo-Erwartung +0.57; Europapokal (4 Sp.): xG-Residuum -0.67/Sp.; xG-Korrektur -15 Elo; Tempo ×0.96
- **FC Lugano**: Elo 1660 → 1637; Liga (matchpulse, 16 Sp.): xG 1.88:1.38/Sp., Elo-Erwartung +0.64; Europapokal (4 Sp.): xG-Residuum -1.46/Sp.; xG-Korrektur -23 Elo; Tempo ×0.99
- **Getafe**: Elo 1627 → 1622; Liga (football-data-xg, 15 Sp.): xG 0.72:1.62/Sp., Elo-Erwartung -0.75; Europapokal (4 Sp.): xG-Residuum +0.09/Sp.; xG-Korrektur -5 Elo; Tempo ×0.94
- **Inter Club d'Escaldes**: Elo 1439 → 1438; Europapokal (4 Sp.): xG-Residuum -0.05/Sp.; xG-Korrektur -1 Elo
- **Lincoln Red Imps FC**: Elo 1360 → 1327; Europapokal (4 Sp.): xG-Residuum -1.37/Sp.; xG-Korrektur -34 Elo
- **FC Midtjylland**: Elo 1709 → 1686; Liga (matchpulse, 17 Sp.): xG 1.70:1.26/Sp., Elo-Erwartung +0.81; Europapokal (4 Sp.): xG-Residuum -0.46/Sp.; xG-Korrektur -23 Elo; Tempo ×0.99
- **Trabzonspor**: Elo 1715 → 1714; Liga (matchpulse, 14 Sp.): xG 1.95:1.45/Sp., Elo-Erwartung +0.51; Europapokal (4 Sp.): xG-Residuum +0.01/Sp.; xG-Korrektur -0 Elo; Tempo ×1.04
- **FK Jablonec**: Elo 1559 → 1597; Europapokal (4 Sp.): xG-Residuum +1.56/Sp.; xG-Korrektur +38 Elo
- **KuPS**: Elo 1468 → 1468; Europapokal (4 Sp.): xG-Residuum -0.01/Sp.; xG-Korrektur -0 Elo
- **CSKA Sofia**: Elo 1523 → 1548; Europapokal (4 Sp.): xG-Residuum +1.03/Sp.; xG-Korrektur +25 Elo
- **FC Iberia 1999**: Elo 1383 → 1392; Europapokal (4 Sp.): xG-Residuum +0.35/Sp.; xG-Korrektur +9 Elo
- **FK Crvena Zvezda**: Elo 1672 → 1684; Europapokal (4 Sp.): xG-Residuum +0.49/Sp.; xG-Korrektur +12 Elo
- **Riga**: Elo 1499 → 1492; Europapokal (4 Sp.): xG-Residuum -0.28/Sp.; xG-Korrektur -7 Elo
- **Atalanta**: Elo 1787 → 1767; Liga (football-data-xg, 14 Sp.): xG 1.67:1.87/Sp., Elo-Erwartung +0.19; Europapokal (4 Sp.): xG-Residuum -0.25/Sp.; xG-Korrektur -20 Elo; Tempo ×1.03
- **Brighton**: Elo 1892 → 1900; Liga (football-data-xg, 14 Sp.): xG 1.86:1.40/Sp., Elo-Erwartung +0.24; Europapokal (4 Sp.): xG-Residuum -0.21/Sp.; xG-Korrektur +7 Elo; Tempo ×1.02
- **Monaco**: Elo 1799 → 1780; Liga (football-data-xg, 13 Sp.): xG 1.28:1.23/Sp., Elo-Erwartung +0.48; Europapokal (4 Sp.): xG-Residuum -0.12/Sp.; xG-Korrektur -19 Elo; Tempo ×0.95
- **Heart Of Midlothian**: Elo 1549 → 1564; Liga (matchpulse, 16 Sp.): xG 2.01:1.28/Sp., Elo-Erwartung +0.50; Europapokal (4 Sp.): xG-Residuum +0.41/Sp.; xG-Korrektur +15 Elo; Tempo ×1.00
- **Borac Banja Luka**: Elo 1491 → 1476; Europapokal (4 Sp.): xG-Residuum -0.63/Sp.; xG-Korrektur -15 Elo
- **Aarhus**: Elo 1610 → 1610; Liga (matchpulse, 17 Sp.): xG 1.68:1.43/Sp., Elo-Erwartung +0.22; Europapokal (4 Sp.): xG-Residuum -0.11/Sp.; xG-Korrektur +0 Elo; Tempo ×1.01
- **Twente**: Elo 1678 → 1728; Liga (matchpulse, 15 Sp.): xG 2.37:0.93/Sp., Elo-Erwartung +0.60; Europapokal (4 Sp.): xG-Residuum +1.06/Sp.; xG-Korrektur +50 Elo; Tempo ×1.00
- **HNK Hajduk Split**: Elo 1602 → 1600; Europapokal (4 Sp.): xG-Residuum -0.08/Sp.; xG-Korrektur -2 Elo
- **FC Nordsjaelland**: Elo 1634 → 1641; Liga (matchpulse, 17 Sp.): xG 2.01:1.21/Sp., Elo-Erwartung +0.36; Europapokal (4 Sp.): xG-Residuum -1.20/Sp.; xG-Korrektur +7 Elo; Tempo ×1.02
- **St. Truiden**: Elo 1627 → 1637; Liga (matchpulse, 13 Sp.): xG 1.86:1.63/Sp., Elo-Erwartung +0.06; Europapokal (4 Sp.): xG-Residuum +0.25/Sp.; xG-Korrektur +10 Elo; Tempo ×1.03
- **Ajax**: Elo 1729 → 1725; Liga (matchpulse, 14 Sp.): xG 2.02:1.30/Sp., Elo-Erwartung +0.90; Europapokal (4 Sp.): xG-Residuum +0.31/Sp.; xG-Korrektur -4 Elo; Tempo ×1.00
- **FC Thun**: Elo 1548 → 1530; Liga (matchpulse, 16 Sp.): xG 1.47:1.96/Sp., Elo-Erwartung -0.02; Europapokal (4 Sp.): xG-Residuum +0.23/Sp.; xG-Korrektur -19 Elo; Tempo ×1.01
- **Gent**: Elo 1635 → 1636; Liga (matchpulse, 13 Sp.): xG 1.32:1.06/Sp., Elo-Erwartung +0.11; Europapokal (4 Sp.): xG-Residuum -0.42/Sp.; xG-Korrektur +1 Elo; Tempo ×0.95
- **Mjallby AIF**: Elo 1507 → 1502; Liga (matchpulse, 30 Sp.): xG 1.38:1.63/Sp., Elo-Erwartung -0.06; Europapokal (4 Sp.): xG-Residuum +0.80/Sp.; xG-Korrektur -5 Elo; Tempo ×1.00
- **Pafos**: Elo 1580 → 1556; Europapokal (4 Sp.): xG-Residuum -0.97/Sp.; xG-Korrektur -24 Elo
- **Egnatia Rrogozhinë**: Elo 1432 → 1445; Europapokal (4 Sp.): xG-Residuum +0.56/Sp.; xG-Korrektur +14 Elo
- **Kauno Žalgiris**: Elo 1384 → 1399; Europapokal (4 Sp.): xG-Residuum +0.62/Sp.; xG-Korrektur +15 Elo

</details>

## Schattentest (gespeicherte Vorhersagen vor Anstoß)
- 151 Spiele ausgewertet, Log-Loss 1X2 Modell 0.970
- Gegen Pinnacle (151 Spiele): Modell 0.970 vs. Pinnacle 0.949 (kleiner = besser)
- Value-Wetten: 220, Ergebnis -0.13 Einheiten, ROI -0.1 %
- Kleine Stichproben schwanken stark – erst ab ~150 Spielen aussagekräftig.

## Methode (Kurzfassung)
Elo-Stärke (ClubElo, solange gesperrt eigene Fortschreibung ab letztem ClubElo-Stand) → Tormatrix (Poisson, Dixon-Coles). Torniveau, Steigung und Heimvorteil (getrennt für Heim-Favorit und Heim-Außenseiter) per Maximum Likelihood an Europapokal-Hauptrunden mit Vor-Spiel-Elo geschätzt, Qualifikation ausgeschlossen. xG-Korrektur: 50% des Residuums (xG-Differenz minus Elo-Erwartung) × n/(n+10), max. ±100 Elo. Tempo aus Liga-xG verschiebt nur Über/Unter. Annahmen (Prior, Anteile) sind im Code als Konstanten markiert und werden über den Schattentest überprüft.
