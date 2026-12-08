# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 08.12.2026 18:06 (Wien), Spiele 08.12. bis 10.12.2026

## Datenbasis
- Elo: ClubElo live (589 Teams zugeordnet)
- Ergebnisbasis: 40836 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1158 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-185 Elo, 2 Sp.), Gibraltar (-350 Elo, 50 Sp.), Hungary (-120 Elo, 4 Sp.), Iceland (-115 Elo, 4 Sp.), San-Marino (-470 Elo, 28 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 879 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.39 Tore je Team bei Gleichstand, Steigung 0.838 (fest an ClubElo-Siegerwartung, 172 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 56 Elo, Heimteam Außenseiter 76 Elo (reiner Fit 55 / 80, Tore 1.40; Richtung Prior geschrumpft)
- xG: Liga-xG für 77 Teams, Europapokal-xG aus 240 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 279 | 3.54 | 3.00 | ×1.119 | 51 % |
| Conference League | 321 | 2.63 | 2.99 | ×0.919 | 48 % |
| Europa League | 279 | 2.79 | 2.94 | ×0.966 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 424 | 66.7 % | 62.8 % |
| Heimteam Außenseiter | 452 | 31.9 % | 30.2 % |

## Value-Kandidaten (Bet365)
| Anstoß | Spiel | Markt | Modell | Pinnacle | Quote | Edge |
|---|---|---|---|---|---|---|
| Do 10.12. 18:45 | Hapoel Beer Sheva – Juventus | 1 | 20 % | 10 % | 9.50 | +88.0 % |
| Do 10.12. 18:45 | Ararat-Armenia – NEC Nijmegen | 1 | 24 % | 15 % | 7.00 | +70.7 % |
| Do 10.12. 18:45 | KuPS – CSKA Sofia | 1 | 36 % | 23 % | 4.50 | +60.2 % |
| Do 10.12. 18:45 | Getafe – Inter Club d'Escaldes | 2 | 12 % | 6 % | 13.00 | +57.5 % |
| Do 10.12. 18:45 | Getafe – Inter Club d'Escaldes | X | 21 % | 13 % | 7.00 | +44.2 % |
| Do 10.12. 18:45 | Hapoel Beer Sheva – Juventus | X | 25 % | 15 % | 5.75 | +41.6 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | 2 | 20 % | 15 % | 7.00 | +39.6 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | 2 | 20 % | 13 % | 6.50 | +32.3 % |
| Di 08.12. 18:45 | Viking – Feyenoord | U2.5 | 39 % | 28 % | 3.40 | +31.0 % |
| Do 10.12. 21:00 | Levski Sofia – Lillestrom | 2 | 26 % | 20 % | 5.00 | +29.8 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | U2.5 | 38 % | 27 % | 3.40 | +29.8 % |
| Di 08.12. 21:00 | Manchester United – RB Leipzig | U2.5 | 37 % | 27 % | 3.50 | +28.0 % |
| Do 10.12. 18:45 | Ararat-Armenia – NEC Nijmegen | X | 26 % | 17 % | 5.00 | +27.8 % |
| Do 10.12. 18:45 | Anderlecht – 1899 Hoffenheim | U2.5 | 51 % | 38 % | 2.50 | +27.3 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | X | 24 % | 18 % | 5.25 | +27.1 % |
| Do 10.12. 21:00 | Bournemouth – Plzen | X | 17 % | 12 % | 7.50 | +25.5 % |
| Mi 09.12. 18:45 | Slovan Bratislava – Shakhtar Donetsk | 1 | 25 % | 19 % | 5.00 | +25.2 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | U2.5 | 50 % | 36 % | 2.50 | +25.0 % |
| Di 08.12. 21:00 | AEK Athens FC – Galatasaray | 2 | 43 % | 33 % | 2.90 | +24.3 % |
| Do 10.12. 21:00 | Aarhus – Twente | 1 | 31 % | 23 % | 4.00 | +23.6 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | U2.5 | 47 % | 36 % | 2.62 | +23.3 % |
| Do 10.12. 21:00 | Bournemouth – Plzen | U2.5 | 38 % | 30 % | 3.20 | +23.2 % |
| Do 10.12. 21:00 | St. Truiden – Ajax | U2.5 | 52 % | 39 % | 2.35 | +22.1 % |
| Do 10.12. 21:00 | St. Truiden – Ajax | 1 | 35 % | 27 % | 3.50 | +21.9 % |
| Do 10.12. 18:45 | Trabzonspor – FK Jablonec | X | 23 % | 19 % | 5.25 | +21.6 % |
| Do 10.12. 18:45 | Celje – Olympiakos Piraeus | 1 | 21 % | 15 % | 5.75 | +21.3 % |
| Do 10.12. 21:00 | Bayer Leverkusen – Beşiktaş | U2.5 | 44 % | 33 % | 2.75 | +21.3 % |
| Do 10.12. 18:45 | Omonia Nicosia – Celtic | 1 | 38 % | 31 % | 3.10 | +19.2 % |
| Do 10.12. 21:00 | FC Thun – Gent | 1 | 32 % | 26 % | 3.70 | +19.0 % |
| Do 10.12. 16:30 | Kairat Almaty – Universitatea Craiova | 2 | 48 % | 40 % | 2.45 | +18.6 % |
| Di 08.12. 21:00 | AS Roma – Sporting CP | 2 | 21 % | 17 % | 5.50 | +18.1 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | U2.5 | 34 % | – | 3.50 | +17.4 % |
| Do 10.12. 21:00 | Brighton – Monaco | U2.5 | 50 % | 40 % | 2.35 | +16.7 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | 1 | 58 % | 47 % | 2.00 | +16.2 % |
| Mi 09.12. 21:00 | Lens – Bodo/Glimt | U2.5 | 39 % | 33 % | 3.00 | +16.0 % |
| Do 10.12. 18:45 | Jagiellonia – Crystal Palace | 1 | 24 % | 21 % | 4.75 | +15.2 % |
| Do 10.12. 18:45 | Omonia Nicosia – Celtic | U2.5 | 48 % | 40 % | 2.38 | +14.8 % |
| Do 10.12. 21:00 | FC Thun – Gent | U2.5 | 54 % | 44 % | 2.10 | +14.4 % |
| Do 10.12. 18:45 | Lincoln Red Imps FC – FC Midtjylland | U2.5 | 42 % | 35 % | 2.70 | +14.2 % |
| Do 10.12. 18:45 | FC Copenhagen – FC Lugano | 2 | 27 % | 23 % | 4.20 | +13.6 % |
| Do 10.12. 18:45 | Trabzonspor – FK Jablonec | U2.5 | 47 % | 38 % | 2.40 | +13.6 % |
| Do 10.12. 21:00 | Lech Poznan – Ferencvarosi TC | 1 | 40 % | 34 % | 2.80 | +13.4 % |
| Do 10.12. 21:00 | Aarhus – Twente | U2.5 | 53 % | 42 % | 2.15 | +13.1 % |
| Do 10.12. 21:00 | Lyon – Union St. Gilloise | 2 | 35 % | 30 % | 3.25 | +12.8 % |
| Do 10.12. 21:00 | Brighton – Monaco | X | 24 % | 22 % | 4.75 | +12.7 % |
| Mi 09.12. 18:45 | Real Betis – Como | 1 | 45 % | 37 % | 2.50 | +12.1 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | X | 25 % | 20 % | 4.50 | +11.8 % |
| Do 10.12. 21:00 | Benfica – OFI | U2.5 | 28 % | 24 % | 4.00 | +11.7 % |
| Do 10.12. 18:45 | FC Copenhagen – FC Lugano | U2.5 | 54 % | 46 % | 2.08 | +11.7 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | 1 | 32 % | 27 % | 3.50 | +11.6 % |
| Do 10.12. 21:00 | Red Bull Salzburg – Sparta Praha | U2.5 | 47 % | 38 % | 2.38 | +11.6 % |
| Do 10.12. 18:45 | Riga – Atalanta | U2.5 | 46 % | 38 % | 2.40 | +11.3 % |
| Do 10.12. 18:45 | Jagiellonia – Crystal Palace | U2.5 | 47 % | 39 % | 2.38 | +11.3 % |
| Di 08.12. 21:00 | Bayern München – Slavia Praha | U2.5 | 26 % | – | 4.33 | +10.7 % |
| Do 10.12. 18:45 | KuPS – CSKA Sofia | U2.5 | 53 % | 45 % | 2.08 | +10.2 % |
| Mi 09.12. 21:00 | Liverpool – FC Porto | 2 | 18 % | 16 % | 6.25 | +9.9 % |
| Do 10.12. 21:00 | HNK Hajduk Split – FC Nordsjaelland | U2.5 | 52 % | 43 % | 2.10 | +9.7 % |
| Do 10.12. 18:45 | Brann – SC Braga | U2.5 | 52 % | 45 % | 2.10 | +9.5 % |
| Do 10.12. 21:00 | Real Sociedad – Torreense | U2.5 | 32 % | 28 % | 3.40 | +9.3 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | 2 | 29 % | 25 % | 3.75 | +8.8 % |
| Do 10.12. 18:45 | Anderlecht – 1899 Hoffenheim | 1 | 41 % | 36 % | 2.60 | +7.7 % |
| Mi 09.12. 21:00 | Borussia Dortmund – Inter | U2.5 | 39 % | 33 % | 2.75 | +7.7 % |
| Di 08.12. 21:00 | AEK Athens FC – Galatasaray | O2.5 | 62 % | 56 % | 1.73 | +7.4 % |
| Di 08.12. 21:00 | AS Roma – Sporting CP | U2.5 | 36 % | 32 % | 3.00 | +7.2 % |
| Do 10.12. 18:45 | Marseille – Celta Vigo | 1 | 47 % | 42 % | 2.30 | +7.2 % |
| Do 10.12. 18:45 | FC Iberia 1999 – FK Crvena Zvezda | U2.5 | 46 % | 40 % | 2.30 | +6.8 % |
| Do 10.12. 21:00 | FC Thun – Gent | X | 28 % | 25 % | 3.75 | +5.8 % |
| Do 10.12. 18:45 | Jagiellonia – Crystal Palace | X | 25 % | 22 % | 4.20 | +5.6 % |
| Do 10.12. 18:45 | Celje – Olympiakos Piraeus | X | 24 % | 22 % | 4.33 | +5.6 % |
| Mi 09.12. 21:00 | PSV Eindhoven – Atletico Madrid | U2.5 | 38 % | 34 % | 2.75 | +5.1 % |
| Do 10.12. 21:00 | Lech Poznan – Ferencvarosi TC | U2.5 | 50 % | 44 % | 2.10 | +5.0 % |

Prüfen (Modell weicht stark vom Markt ab – meist fehlt Info zu Kader/Rotation):
- Hapoel Beer Sheva – Juventus: U2.5 Modell 49 % vs. Pinnacle 34 %
- Ararat-Armenia – NEC Nijmegen: U2.5 Modell 48 % vs. Pinnacle 31 %

## Champions League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Di 08.12. 18:45 | Villarreal – Sabah FA | 1826 : 1547 | 3.15 : 0.77 | 83 % | 11 % | 6 % | 75 % | 52 % | 83 % / 11 % / 6 % |
| Di 08.12. 18:45 | Viking – Feyenoord | 1695 : 1725 | 1.74 : 1.43 | 44 % | 24 % | 31 % | 61 % | 63 % | 45 % / 23 % / 32 % |
| Di 08.12. 21:00 | Manchester United – RB Leipzig | 1823 : 1849 | 1.80 : 1.46 | 45 % | 24 % | 31 % | 63 % | 65 % | 47 % / 23 % / 30 % |
| Di 08.12. 21:00 | Aston Villa – Paris Saint Germain | 1879 : 1996 | 1.43 : 1.71 | 32 % | 25 % | 44 % | 61 % | 63 % | 27 % / 25 % / 48 % |
| Di 08.12. 21:00 | Bayern München – Slavia Praha | 2036 : 1773 | 3.08 : 0.81 | 82 % | 12 % | 6 % | 74 % | 53 % | 80 % / 12 % / 8 % |
| Di 08.12. 21:00 | Napoli – Club Brugge KV | 1815 : 1807 | 1.81 : 1.38 | 47 % | 24 % | 29 % | 62 % | 63 % | 52 % / 23 % / 25 % |
| Di 08.12. 21:00 | AS Roma – Sporting CP | 1891 : 1820 | 2.09 : 1.23 | 57 % | 22 % | 21 % | 64 % | 62 % | 62 % / 21 % / 17 % |
| Di 08.12. 21:00 | Barcelona – Manchester City | 2065 : 1987 | 2.18 : 1.25 | 58 % | 21 % | 21 % | 66 % | 64 % | 47 % / 23 % / 30 % |
| Di 08.12. 21:00 | AEK Athens FC – Galatasaray | 1702 : 1814 | 1.48 : 1.72 | 33 % | 24 % | 43 % | 62 % | 64 % | 39 % / 28 % / 33 % |
| Mi 09.12. 18:45 | Real Betis – Como | 1806 : 1832 | 1.74 : 1.41 | 45 % | 24 % | 31 % | 61 % | 63 % | 37 % / 25 % / 38 % |
| Mi 09.12. 18:45 | Slovan Bratislava – Shakhtar Donetsk | 1516 : 1688 | 1.27 : 1.90 | 25 % | 23 % | 52 % | 62 % | 62 % | 19 % / 23 % / 59 % |
| Mi 09.12. 21:00 | Liverpool – FC Porto | 1939 : 1831 | 2.24 : 1.12 | 62 % | 20 % | 18 % | 65 % | 61 % | 64 % / 20 % / 16 % |
| Mi 09.12. 21:00 | Arsenal – Real Madrid | 2012 : 2008 | 1.77 : 1.37 | 46 % | 24 % | 29 % | 61 % | 62 % | 44 % / 24 % / 32 % |
| Mi 09.12. 21:00 | Lens – Bodo/Glimt | 1762 : 1781 | 1.77 : 1.39 | 46 % | 24 % | 30 % | 61 % | 63 % | 41 % / 24 % / 35 % |
| Mi 09.12. 21:00 | Borussia Dortmund – Inter | 1880 : 1949 | 1.60 : 1.55 | 39 % | 25 % | 37 % | 61 % | 63 % | 38 % / 25 % / 37 % |
| Mi 09.12. 21:00 | VfB Stuttgart – Lille | 1796 : 1769 | 1.86 : 1.32 | 50 % | 24 % | 27 % | 62 % | 62 % | 52 % / 23 % / 24 % |
| Mi 09.12. 21:00 | PSV Eindhoven – Atletico Madrid | 1770 : 1903 | 1.40 : 1.79 | 30 % | 24 % | 46 % | 62 % | 63 % | 28 % / 23 % / 49 % |
| Mi 09.12. 21:00 | Lask Linz – Fenerbahçe | 1663 : 1786 | 1.44 : 1.75 | 31 % | 24 % | 45 % | 62 % | 64 % | 34 % / 26 % / 41 % |

<details><summary>Herleitung je Team</summary>

- **Villarreal**: Elo 1805 → 1826; Liga (football-data-xg, 15 Sp.): xG 1.84:1.18/Sp., Elo-Erwartung +0.16; Europapokal (5 Sp.): xG-Residuum -0.05/Sp.; xG-Korrektur +21 Elo; Tempo ×1.01
- **Sabah FA**: Elo 1567 → 1547; Europapokal (5 Sp.): xG-Residuum -0.68/Sp.; xG-Korrektur -19 Elo
- **Viking**: Elo 1709 → 1695; Liga (matchpulse, 29 Sp.): xG 2.11:1.17/Sp., Elo-Erwartung +1.08; Europapokal (5 Sp.): xG-Residuum -0.63/Sp.; xG-Korrektur -14 Elo; Tempo ×1.01
- **Feyenoord**: Elo 1691 → 1725; Liga (matchpulse, 15 Sp.): xG 2.52:1.16/Sp., Elo-Erwartung +0.70; Europapokal (5 Sp.): xG-Residuum +0.40/Sp.; xG-Korrektur +34 Elo; Tempo ×1.02
- **Manchester United**: Elo 1835 → 1823; Liga (football-data-xg, 14 Sp.): xG 1.71:1.98/Sp., Elo-Erwartung +0.04; Europapokal (5 Sp.): xG-Residuum +0.01/Sp.; xG-Korrektur -13 Elo; Tempo ×1.05
- **RB Leipzig**: Elo 1833 → 1849; Liga (matchpulse, 12 Sp.): xG 2.54:1.64/Sp., Elo-Erwartung +0.43; Europapokal (5 Sp.): xG-Residuum -0.11/Sp.; xG-Korrektur +16 Elo; Tempo ×1.03
- **Aston Villa**: Elo 1889 → 1879; Liga (football-data-xg, 14 Sp.): xG 1.47:1.61/Sp., Elo-Erwartung +0.24; Europapokal (5 Sp.): xG-Residuum +0.34/Sp.; xG-Korrektur -10 Elo; Tempo ×1.01
- **Paris Saint Germain**: Elo 1991 → 1996; Europapokal (5 Sp.): xG-Residuum +0.18/Sp.; xG-Korrektur +5 Elo
- **Bayern München**: Elo 2028 → 2036; Liga (matchpulse, 12 Sp.): xG 2.98:1.08/Sp., Elo-Erwartung +1.66; Europapokal (5 Sp.): xG-Residuum -0.08/Sp.; xG-Korrektur +8 Elo; Tempo ×1.03
- **Slavia Praha**: Elo 1750 → 1773; Europapokal (5 Sp.): xG-Residuum +0.80/Sp.; xG-Korrektur +23 Elo
- **Napoli**: Elo 1813 → 1815; Liga (football-data-xg, 14 Sp.): xG 1.86:1.18/Sp., Elo-Erwartung +0.37; Europapokal (5 Sp.): xG-Residuum -0.75/Sp.; xG-Korrektur +2 Elo; Tempo ×1.00
- **Club Brugge KV**: Elo 1812 → 1807; Liga (matchpulse, 13 Sp.): xG 2.41:1.11/Sp., Elo-Erwartung +1.20; Europapokal (5 Sp.): xG-Residuum -0.58/Sp.; xG-Korrektur -5 Elo; Tempo ×1.04
- **AS Roma**: Elo 1871 → 1891; Liga (football-data-xg, 14 Sp.): xG 2.52:1.27/Sp., Elo-Erwartung +0.72; Europapokal (5 Sp.): xG-Residuum -0.14/Sp.; xG-Korrektur +20 Elo; Tempo ×1.05
- **Sporting CP**: Elo 1854 → 1820; Liga (matchpulse, 13 Sp.): xG 1.64:0.96/Sp., Elo-Erwartung +1.54; Europapokal (5 Sp.): xG-Residuum +0.05/Sp.; xG-Korrektur -34 Elo; Tempo ×1.00
- **Barcelona**: Elo 2043 → 2065; Liga (football-data-xg, 16 Sp.): xG 3.21:1.04/Sp., Elo-Erwartung +1.64; Europapokal (5 Sp.): xG-Residuum -0.12/Sp.; xG-Korrektur +21 Elo; Tempo ×1.10
- **Manchester City**: Elo 1996 → 1987; Liga (football-data-xg, 14 Sp.): xG 1.91:1.28/Sp., Elo-Erwartung +0.88; Europapokal (5 Sp.): xG-Residuum +0.09/Sp.; xG-Korrektur -9 Elo; Tempo ×1.02
- **AEK Athens FC**: Elo 1695 → 1702; Liga (football-data-xg, 11 Sp.): xG 2.07:0.88/Sp., Elo-Erwartung +0.97; Europapokal (5 Sp.): xG-Residuum -0.07/Sp.; xG-Korrektur +7 Elo; Tempo ×1.03
- **Galatasaray**: Elo 1831 → 1814; Liga (matchpulse, 14 Sp.): xG 2.06:1.11/Sp., Elo-Erwartung +1.25; Europapokal (5 Sp.): xG-Residuum -0.33/Sp.; xG-Korrektur -17 Elo; Tempo ×1.03
- **Real Betis**: Elo 1833 → 1806; Liga (football-data-xg, 15 Sp.): xG 1.51:1.83/Sp., Elo-Erwartung +0.33; Europapokal (5 Sp.): xG-Residuum +0.05/Sp.; xG-Korrektur -27 Elo; Tempo ×1.03
- **Como**: Elo 1823 → 1832; Liga (football-data-xg, 14 Sp.): xG 1.56:1.23/Sp., Elo-Erwartung +0.43; Europapokal (5 Sp.): xG-Residuum +0.88/Sp.; xG-Korrektur +9 Elo; Tempo ×0.98
- **Slovan Bratislava**: Elo 1540 → 1516; Europapokal (5 Sp.): xG-Residuum -0.82/Sp.; xG-Korrektur -23 Elo
- **Shakhtar Donetsk**: Elo 1667 → 1688; Europapokal (5 Sp.): xG-Residuum +0.74/Sp.; xG-Korrektur +21 Elo
- **Liverpool**: Elo 1941 → 1939; Liga (football-data-xg, 14 Sp.): xG 1.79:1.29/Sp., Elo-Erwartung +0.55; Europapokal (5 Sp.): xG-Residuum -0.02/Sp.; xG-Korrektur -2 Elo; Tempo ×1.01
- **FC Porto**: Elo 1849 → 1831; Liga (matchpulse, 13 Sp.): xG 2.07:0.80/Sp., Elo-Erwartung +1.51; Europapokal (5 Sp.): xG-Residuum -0.57/Sp.; xG-Korrektur -18 Elo; Tempo ×1.03
- **Arsenal (England)**: Elo 2034 → 2012; Liga (football-data-xg, 14 Sp.): xG 1.67:0.95/Sp., Elo-Erwartung +1.12; Europapokal (5 Sp.): xG-Residuum -0.34/Sp.; xG-Korrektur -22 Elo; Tempo ×0.97
- **Real Madrid**: Elo 1995 → 2008; Liga (football-data-xg, 16 Sp.): xG 2.35:0.96/Sp., Elo-Erwartung +1.32; Europapokal (5 Sp.): xG-Residuum +0.69/Sp.; xG-Korrektur +13 Elo; Tempo ×1.03
- **Lens**: Elo 1765 → 1762; Liga (football-data-xg, 13 Sp.): xG 1.81:1.37/Sp., Elo-Erwartung +0.30; Europapokal (5 Sp.): xG-Residuum -0.54/Sp.; xG-Korrektur -3 Elo; Tempo ×1.00
- **Bodo/Glimt**: Elo 1788 → 1781; Liga (matchpulse, 29 Sp.): xG 2.41:1.00/Sp., Elo-Erwartung +1.60; Europapokal (5 Sp.): xG-Residuum +0.33/Sp.; xG-Korrektur -7 Elo; Tempo ×1.02
- **Borussia Dortmund**: Elo 1903 → 1880; Liga (matchpulse, 12 Sp.): xG 1.56:1.52/Sp., Elo-Erwartung +0.85; Europapokal (5 Sp.): xG-Residuum +0.47/Sp.; xG-Korrektur -24 Elo; Tempo ×0.97
- **Inter**: Elo 1950 → 1949; Liga (football-data-xg, 14 Sp.): xG 2.65:1.22/Sp., Elo-Erwartung +1.21; Europapokal (5 Sp.): xG-Residuum -0.72/Sp.; xG-Korrektur -2 Elo; Tempo ×1.06
- **VfB Stuttgart**: Elo 1803 → 1796; Liga (matchpulse, 12 Sp.): xG 2.02:2.16/Sp., Elo-Erwartung +0.25; Europapokal (5 Sp.): xG-Residuum +0.51/Sp.; xG-Korrektur -7 Elo; Tempo ×1.03
- **Lille**: Elo 1770 → 1769; Liga (football-data-xg, 13 Sp.): xG 1.49:1.39/Sp., Elo-Erwartung +0.33; Europapokal (5 Sp.): xG-Residuum +0.51/Sp.; xG-Korrektur -1 Elo; Tempo ×0.98
- **PSV Eindhoven**: Elo 1792 → 1770; Liga (matchpulse, 15 Sp.): xG 2.29:1.39/Sp., Elo-Erwartung +1.33; Europapokal (5 Sp.): xG-Residuum -0.27/Sp.; xG-Korrektur -22 Elo; Tempo ×1.02
- **Atletico Madrid**: Elo 1909 → 1903; Liga (football-data-xg, 16 Sp.): xG 1.86:1.21/Sp., Elo-Erwartung +0.78; Europapokal (5 Sp.): xG-Residuum +0.00/Sp.; xG-Korrektur -6 Elo; Tempo ×1.01
- **Lask Linz**: Elo 1643 → 1663; Liga (matchpulse, 15 Sp.): xG 2.10:1.16/Sp., Elo-Erwartung +0.64; Europapokal (5 Sp.): xG-Residuum +0.49/Sp.; xG-Korrektur +20 Elo; Tempo ×1.00
- **Fenerbahçe**: Elo 1786 → 1786; Liga (matchpulse, 14 Sp.): xG 2.12:1.27/Sp., Elo-Erwartung +0.96; Europapokal (5 Sp.): xG-Residuum +0.29/Sp.; xG-Korrektur -0 Elo; Tempo ×1.04

</details>

## Europa League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Do 10.12. 18:45 | Marseille – Celta Vigo | 1748 : 1752 | 1.60 : 1.18 | 47 % | 26 % | 28 % | 53 % | 56 % | 42 % / 28 % / 31 % |
| Do 10.12. 18:45 | Rennes – Dinamo Zagreb | 1717 : 1668 | 1.72 : 1.11 | 51 % | 25 % | 24 % | 54 % | 56 % | 55 % / 23 % / 22 % |
| Do 10.12. 18:45 | AZ Alkmaar – Sturm Graz | 1707 : 1624 | 1.79 : 1.00 | 55 % | 24 % | 20 % | 53 % | 53 % | 68 % / 18 % / 13 % |
| Do 10.12. 18:45 | Jagiellonia – Crystal Palace | 1590 : 1768 | 1.11 : 1.70 | 24 % | 25 % | 51 % | 53 % | 55 % | 21 % / 22 % / 58 % |
| Do 10.12. 18:45 | Anderlecht – 1899 Hoffenheim | 1701 : 1738 | 1.43 : 1.21 | 41 % | 27 % | 31 % | 49 % | 54 % | 36 % / 26 % / 38 % |
| Do 10.12. 18:45 | Hapoel Beer Sheva – Juventus | 1615 : 1836 | 0.95 : 1.75 | 20 % | 25 % | 56 % | 51 % | 51 % | 10 % / 15 % / 75 % |
| Do 10.12. 18:45 | Omonia Nicosia – Celtic | 1615 : 1677 | 1.41 : 1.33 | 38 % | 27 % | 35 % | 52 % | 56 % | 31 % / 26 % / 43 % |
| Do 10.12. 18:45 | Ararat-Armenia – NEC Nijmegen | 1433 : 1609 | 1.09 : 1.66 | 24 % | 26 % | 50 % | 52 % | 54 % | 15 % / 17 % / 68 % |
| Do 10.12. 18:45 | Celje – Olympiakos Piraeus | 1534 : 1742 | 1.02 : 1.78 | 21 % | 24 % | 55 % | 53 % | 54 % | 15 % / 22 % / 63 % |
| Do 10.12. 21:00 | Bournemouth – Plzen | 1903 : 1678 | 2.43 : 0.75 | 74 % | 17 % | 9 % | 62 % | 48 % | 79 % / 12 % / 8 % |
| Do 10.12. 21:00 | Lyon – Union St. Gilloise | 1756 : 1820 | 1.35 : 1.28 | 38 % | 27 % | 35 % | 49 % | 54 % | 43 % / 27 % / 30 % |
| Do 10.12. 21:00 | Bayer Leverkusen – Beşiktaş | 1889 : 1755 | 2.01 : 0.91 | 63 % | 22 % | 16 % | 56 % | 52 % | 62 % / 20 % / 18 % |
| Do 10.12. 21:00 | Benfica – OFI | 1848 : 1503 | 3.15 : 0.59 | 86 % | 10 % | 4 % | 72 % | 43 % | 84 % / 10 % / 6 % |
| Do 10.12. 21:00 | Lech Poznan – Ferencvarosi TC | 1646 : 1691 | 1.42 : 1.25 | 40 % | 27 % | 32 % | 50 % | 55 % | 34 % / 27 % / 39 % |
| Do 10.12. 21:00 | AC Milan – Sunderland | 1832 : 1740 | 1.81 : 0.98 | 56 % | 24 % | 20 % | 53 % | 53 % | 55 % / 25 % / 21 % |
| Do 10.12. 21:00 | Real Sociedad – Torreense | 1739 : 1441 | 2.85 : 0.65 | 82 % | 12 % | 6 % | 68 % | 45 % | 80 % / 15 % / 5 % |
| Do 10.12. 21:00 | Red Bull Salzburg – Sparta Praha | 1680 : 1628 | 1.71 : 1.09 | 51 % | 25 % | 24 % | 53 % | 55 % | 48 % / 24 % / 28 % |
| Do 10.12. 21:00 | Levski Sofia – Lillestrom | 1567 : 1537 | 1.59 : 1.11 | 48 % | 26 % | 26 % | 51 % | 54 % | 56 % / 25 % / 20 % |

<details><summary>Herleitung je Team</summary>

- **Marseille**: Elo 1779 → 1748; Liga (football-data-xg, 13 Sp.): xG 1.75:2.16/Sp., Elo-Erwartung +0.38; Europapokal (4 Sp.): xG-Residuum +0.16/Sp.; xG-Korrektur -30 Elo; Tempo ×1.05
- **Celta Vigo**: Elo 1730 → 1752; Europapokal (5 Sp.): xG-Residuum +0.75/Sp.; xG-Korrektur +22 Elo
- **Rennes**: Elo 1733 → 1717; Liga (football-data-xg, 13 Sp.): xG 1.94:2.05/Sp., Elo-Erwartung +0.11; Europapokal (4 Sp.): xG-Residuum -0.55/Sp.; xG-Korrektur -16 Elo; Tempo ×1.06
- **Dinamo Zagreb**: Elo 1655 → 1668; Europapokal (4 Sp.): xG-Residuum +0.52/Sp.; xG-Korrektur +13 Elo
- **AZ Alkmaar**: Elo 1687 → 1707; Liga (matchpulse, 15 Sp.): xG 2.20:1.21/Sp., Elo-Erwartung +0.67; Europapokal (5 Sp.): xG-Residuum +0.42/Sp.; xG-Korrektur +20 Elo; Tempo ×1.00
- **Sturm Graz**: Elo 1631 → 1624; Liga (matchpulse, 15 Sp.): xG 1.72:1.40/Sp., Elo-Erwartung +0.57; Europapokal (4 Sp.): xG-Residuum +0.33/Sp.; xG-Korrektur -7 Elo; Tempo ×0.99
- **Jagiellonia**: Elo 1594 → 1590; Liga (matchpulse, 15 Sp.): xG 1.71:1.53/Sp., Elo-Erwartung +0.28; Europapokal (5 Sp.): xG-Residuum -0.05/Sp.; xG-Korrektur -5 Elo; Tempo ×1.01
- **Crystal Palace**: Elo 1790 → 1768; Liga (football-data-xg, 14 Sp.): xG 1.32:2.07/Sp., Elo-Erwartung -0.22; Europapokal (4 Sp.): xG-Residuum +0.02/Sp.; xG-Korrektur -23 Elo; Tempo ×1.03
- **Anderlecht**: Elo 1683 → 1701; Liga (matchpulse, 13 Sp.): xG 1.70:0.96/Sp., Elo-Erwartung +0.41; Europapokal (5 Sp.): xG-Residuum +0.33/Sp.; xG-Korrektur +18 Elo; Tempo ×0.97
- **1899 Hoffenheim**: Elo 1727 → 1738; Liga (matchpulse, 12 Sp.): xG 1.78:1.59/Sp., Elo-Erwartung -0.08; Europapokal (4 Sp.): xG-Residuum +0.09/Sp.; xG-Korrektur +12 Elo; Tempo ×0.99
- **Hapoel Beer Sheva**: Elo 1630 → 1615; Europapokal (4 Sp.): xG-Residuum -0.63/Sp.; xG-Korrektur -15 Elo
- **Juventus**: Elo 1836 → 1836; Liga (football-data-xg, 14 Sp.): xG 1.43:0.77/Sp., Elo-Erwartung +0.50; Europapokal (4 Sp.): xG-Residuum -0.53/Sp.; xG-Korrektur +0 Elo; Tempo ×0.92
- **Omonia Nicosia**: Elo 1636 → 1615; Europapokal (5 Sp.): xG-Residuum -0.73/Sp.; xG-Korrektur -21 Elo
- **Celtic**: Elo 1659 → 1677; Liga (matchpulse, 17 Sp.): xG 2.73:1.12/Sp., Elo-Erwartung +1.20; Europapokal (4 Sp.): xG-Residuum -0.06/Sp.; xG-Korrektur +19 Elo; Tempo ×1.04
- **Ararat-Armenia**: Elo 1439 → 1433; Europapokal (4 Sp.): xG-Residuum -0.25/Sp.; xG-Korrektur -6 Elo
- **NEC Nijmegen**: Elo 1611 → 1609; Liga (matchpulse, 15 Sp.): xG 1.68:1.67/Sp., Elo-Erwartung +0.22; Europapokal (4 Sp.): xG-Residuum +0.66/Sp.; xG-Korrektur -1 Elo; Tempo ×1.00
- **Celje**: Elo 1534 → 1534; Europapokal (5 Sp.): xG-Residuum -0.02/Sp.; xG-Korrektur -1 Elo
- **Olympiakos Piraeus**: Elo 1743 → 1742; Liga (football-data-xg, 12 Sp.): xG 1.86:0.87/Sp., Elo-Erwartung +1.27; Europapokal (5 Sp.): xG-Residuum +0.61/Sp.; xG-Korrektur -1 Elo; Tempo ×1.01
- **Bournemouth**: Elo 1887 → 1903; Liga (football-data-xg, 14 Sp.): xG 1.83:1.21/Sp., Elo-Erwartung +0.23; Europapokal (4 Sp.): xG-Residuum -0.07/Sp.; xG-Korrektur +16 Elo; Tempo ×1.01
- **Plzen**: Elo 1650 → 1678; Europapokal (4 Sp.): xG-Residuum +1.12/Sp.; xG-Korrektur +28 Elo
- **Lyon**: Elo 1777 → 1756; Liga (football-data-xg, 13 Sp.): xG 1.42:1.30/Sp., Elo-Erwartung +0.37; Europapokal (5 Sp.): xG-Residuum -0.73/Sp.; xG-Korrektur -21 Elo; Tempo ×0.97
- **Union St. Gilloise**: Elo 1828 → 1820; Liga (matchpulse, 13 Sp.): xG 1.95:0.93/Sp., Elo-Erwartung +1.30; Europapokal (4 Sp.): xG-Residuum +0.29/Sp.; xG-Korrektur -8 Elo; Tempo ×0.99
- **Bayer Leverkusen**: Elo 1878 → 1889; Liga (matchpulse, 12 Sp.): xG 2.29:1.50/Sp., Elo-Erwartung +0.70; Europapokal (5 Sp.): xG-Residuum +0.47/Sp.; xG-Korrektur +11 Elo; Tempo ×1.01
- **Beşiktaş**: Elo 1718 → 1755; Liga (matchpulse, 14 Sp.): xG 2.05:0.82/Sp., Elo-Erwartung +0.55; Europapokal (4 Sp.): xG-Residuum +0.60/Sp.; xG-Korrektur +36 Elo; Tempo ×1.00
- **Benfica**: Elo 1860 → 1848; Liga (matchpulse, 13 Sp.): xG 2.21:0.83/Sp., Elo-Erwartung +1.59; Europapokal (5 Sp.): xG-Residuum -0.28/Sp.; xG-Korrektur -13 Elo; Tempo ×1.04
- **OFI**: Elo 1499 → 1503; Liga (football-data-xg, 13 Sp.): xG 1.25:1.22/Sp., Elo-Erwartung -0.08; Europapokal (4 Sp.): xG-Residuum -0.08/Sp.; xG-Korrektur +4 Elo; Tempo ×0.99
- **Lech Poznan**: Elo 1668 → 1646; Liga (matchpulse, 15 Sp.): xG 1.76:1.17/Sp., Elo-Erwartung +0.72; Europapokal (4 Sp.): xG-Residuum -1.39/Sp.; xG-Korrektur -22 Elo; Tempo ×0.99
- **Ferencvarosi TC**: Elo 1673 → 1691; Europapokal (4 Sp.): xG-Residuum +0.73/Sp.; xG-Korrektur +18 Elo
- **AC Milan**: Elo 1839 → 1832; Liga (football-data-xg, 14 Sp.): xG 1.70:1.18/Sp., Elo-Erwartung +0.52; Europapokal (5 Sp.): xG-Residuum -0.45/Sp.; xG-Korrektur -7 Elo; Tempo ×0.98
- **Sunderland**: Elo 1730 → 1740; Liga (football-data-xg, 14 Sp.): xG 1.31:1.63/Sp., Elo-Erwartung -0.58; Europapokal (5 Sp.): xG-Residuum -0.03/Sp.; xG-Korrektur +10 Elo; Tempo ×1.00
- **Real Sociedad**: Elo 1760 → 1739; Liga (football-data-xg, 16 Sp.): xG 1.43:1.76/Sp., Elo-Erwartung +0.01; Europapokal (4 Sp.): xG-Residuum -0.45/Sp.; xG-Korrektur -21 Elo; Tempo ×1.02
- **Torreense**: Elo 1448 → 1441; Europapokal (4 Sp.): xG-Residuum -0.30/Sp.; xG-Korrektur -7 Elo
- **Red Bull Salzburg**: Elo 1660 → 1680; Liga (matchpulse, 15 Sp.): xG 2.55:1.14/Sp., Elo-Erwartung +0.74; Europapokal (4 Sp.): xG-Residuum -0.79/Sp.; xG-Korrektur +20 Elo; Tempo ×1.03
- **Sparta Praha**: Elo 1631 → 1628; Europapokal (4 Sp.): xG-Residuum -0.11/Sp.; xG-Korrektur -3 Elo
- **Levski Sofia**: Elo 1577 → 1567; Europapokal (4 Sp.): xG-Residuum -0.41/Sp.; xG-Korrektur -10 Elo
- **Lillestrom**: Elo 1532 → 1537; Liga (matchpulse, 29 Sp.): xG 1.52:1.51/Sp., Elo-Erwartung +0.01; Europapokal (4 Sp.): xG-Residuum +0.72/Sp.; xG-Korrektur +6 Elo; Tempo ×0.98

</details>

## Conference League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Do 10.12. 16:30 | Kairat Almaty – Universitatea Craiova | 1438 : 1608 | 1.05 : 1.56 | 25 % | 27 % | 48 % | 48 % | 52 % | 30 % / 30 % / 40 % |
| Do 10.12. 18:45 | SC Freiburg – Panathinaikos | 1810 : 1719 | 1.72 : 0.93 | 55 % | 25 % | 20 % | 49 % | 50 % | 53 % / 25 % / 22 % |
| Do 10.12. 18:45 | Brann – SC Braga | 1553 : 1720 | 1.05 : 1.54 | 25 % | 27 % | 48 % | 48 % | 52 % | 25 % / 26 % / 50 % |
| Do 10.12. 18:45 | FC Copenhagen – FC Lugano | 1654 : 1635 | 1.46 : 1.07 | 45 % | 27 % | 27 % | 46 % | 51 % | 51 % / 26 % / 23 % |
| Do 10.12. 18:45 | Getafe – Inter Club d'Escaldes | 1623 : 1439 | 2.05 : 0.75 | 67 % | 21 % | 12 % | 53 % | 46 % | 81 % / 13 % / 6 % |
| Do 10.12. 18:45 | Lincoln Red Imps FC – FC Midtjylland | 1328 : 1685 | 0.71 : 2.29 | 9 % | 18 % | 73 % | 58 % | 46 % | 14 % / 19 % / 67 % |
| Do 10.12. 18:45 | Trabzonspor – FK Jablonec | 1713 : 1595 | 1.88 : 0.91 | 60 % | 23 % | 17 % | 53 % | 51 % | 64 % / 19 % / 17 % |
| Do 10.12. 18:45 | KuPS – CSKA Sofia | 1469 : 1549 | 1.27 : 1.29 | 36 % | 28 % | 36 % | 47 % | 53 % | 23 % / 25 % / 52 % |
| Do 10.12. 18:45 | FC Iberia 1999 – FK Crvena Zvezda | 1392 : 1684 | 0.81 : 2.01 | 14 % | 21 % | 65 % | 54 % | 49 % | 16 % / 21 % / 62 % |
| Do 10.12. 18:45 | Riga – Atalanta | 1492 : 1766 | 0.86 : 1.96 | 15 % | 22 % | 63 % | 54 % | 50 % | 19 % / 23 % / 59 % |
| Do 10.12. 21:00 | Brighton – Monaco | 1898 : 1779 | 1.82 : 0.87 | 59 % | 24 % | 17 % | 50 % | 49 % | 62 % / 22 % / 16 % |
| Do 10.12. 21:00 | Heart Of Midlothian – Borac Banja Luka | 1564 : 1476 | 1.73 : 0.95 | 55 % | 25 % | 20 % | 50 % | 51 % | 66 % / 20 % / 15 % |
| Do 10.12. 21:00 | Aarhus – Twente | 1609 : 1727 | 1.17 : 1.40 | 31 % | 28 % | 41 % | 47 % | 53 % | 23 % / 24 % / 53 % |
| Do 10.12. 21:00 | HNK Hajduk Split – FC Nordsjaelland | 1600 : 1640 | 1.39 : 1.19 | 41 % | 28 % | 32 % | 48 % | 53 % | 41 % / 27 % / 31 % |
| Do 10.12. 21:00 | St. Truiden – Ajax | 1637 : 1724 | 1.27 : 1.33 | 35 % | 28 % | 38 % | 48 % | 53 % | 27 % / 25 % / 48 % |
| Do 10.12. 21:00 | FC Thun – Gent | 1529 : 1635 | 1.17 : 1.33 | 32 % | 28 % | 40 % | 46 % | 51 % | 26 % / 25 % / 49 % |
| Do 10.12. 21:00 | Mjallby AIF – Pafos | 1500 : 1557 | 1.33 : 1.23 | 39 % | 28 % | 34 % | 47 % | 53 % | 38 % / 28 % / 34 % |
| Do 10.12. 21:00 | Egnatia Rrogozhinë – Kauno Žalgiris | 1446 : 1400 | 1.58 : 1.03 | 50 % | 26 % | 24 % | 48 % | 52 % | 54 % / 25 % / 21 % |

<details><summary>Herleitung je Team</summary>

- **Kairat Almaty**: Elo 1444 → 1438; Europapokal (4 Sp.): xG-Residuum -0.24/Sp.; xG-Korrektur -6 Elo
- **Universitatea Craiova**: Elo 1609 → 1608; Europapokal (4 Sp.): xG-Residuum -0.03/Sp.; xG-Korrektur -1 Elo
- **SC Freiburg**: Elo 1799 → 1810; Liga (matchpulse, 12 Sp.): xG 1.73:1.16/Sp., Elo-Erwartung +0.23; Europapokal (4 Sp.): xG-Residuum -0.24/Sp.; xG-Korrektur +10 Elo; Tempo ×0.95
- **Panathinaikos**: Elo 1681 → 1719; Liga (football-data-xg, 13 Sp.): xG 2.24:0.68/Sp., Elo-Erwartung +0.88; Europapokal (4 Sp.): xG-Residuum +0.81/Sp.; xG-Korrektur +38 Elo; Tempo ×1.03
- **Brann**: Elo 1569 → 1553; Liga (matchpulse, 29 Sp.): xG 1.65:1.69/Sp., Elo-Erwartung +0.23; Europapokal (4 Sp.): xG-Residuum +0.04/Sp.; xG-Korrektur -15 Elo; Tempo ×1.01
- **SC Braga**: Elo 1713 → 1720; Liga (matchpulse, 13 Sp.): xG 1.56:0.77/Sp., Elo-Erwartung +0.65; Europapokal (4 Sp.): xG-Residuum +0.14/Sp.; xG-Korrektur +8 Elo; Tempo ×0.98
- **FC Copenhagen**: Elo 1670 → 1654; Liga (matchpulse, 17 Sp.): xG 1.52:1.10/Sp., Elo-Erwartung +0.60; Europapokal (4 Sp.): xG-Residuum -0.69/Sp.; xG-Korrektur -16 Elo; Tempo ×0.96
- **FC Lugano**: Elo 1660 → 1635; Liga (matchpulse, 16 Sp.): xG 1.88:1.38/Sp., Elo-Erwartung +0.66; Europapokal (4 Sp.): xG-Residuum -1.49/Sp.; xG-Korrektur -25 Elo; Tempo ×0.99
- **Getafe**: Elo 1627 → 1623; Liga (football-data-xg, 15 Sp.): xG 0.72:1.62/Sp., Elo-Erwartung -0.77; Europapokal (4 Sp.): xG-Residuum +0.10/Sp.; xG-Korrektur -4 Elo; Tempo ×0.94
- **Inter Club d'Escaldes**: Elo 1439 → 1439; Europapokal (4 Sp.): xG-Residuum -0.03/Sp.; xG-Korrektur -1 Elo
- **Lincoln Red Imps FC**: Elo 1360 → 1328; Europapokal (4 Sp.): xG-Residuum -1.33/Sp.; xG-Korrektur -33 Elo
- **FC Midtjylland**: Elo 1709 → 1685; Liga (matchpulse, 17 Sp.): xG 1.70:1.26/Sp., Elo-Erwartung +0.84; Europapokal (4 Sp.): xG-Residuum -0.51/Sp.; xG-Korrektur -24 Elo; Tempo ×0.99
- **Trabzonspor**: Elo 1715 → 1713; Liga (matchpulse, 14 Sp.): xG 1.95:1.45/Sp., Elo-Erwartung +0.53; Europapokal (4 Sp.): xG-Residuum -0.03/Sp.; xG-Korrektur -2 Elo; Tempo ×1.04
- **FK Jablonec**: Elo 1556 → 1595; Europapokal (4 Sp.): xG-Residuum +1.62/Sp.; xG-Korrektur +40 Elo
- **KuPS**: Elo 1468 → 1469; Europapokal (4 Sp.): xG-Residuum +0.03/Sp.; xG-Korrektur +1 Elo
- **CSKA Sofia**: Elo 1523 → 1549; Europapokal (4 Sp.): xG-Residuum +1.06/Sp.; xG-Korrektur +26 Elo
- **FC Iberia 1999**: Elo 1383 → 1392; Europapokal (4 Sp.): xG-Residuum +0.34/Sp.; xG-Korrektur +8 Elo
- **FK Crvena Zvezda**: Elo 1672 → 1684; Europapokal (4 Sp.): xG-Residuum +0.50/Sp.; xG-Korrektur +12 Elo
- **Riga**: Elo 1499 → 1492; Europapokal (4 Sp.): xG-Residuum -0.28/Sp.; xG-Korrektur -7 Elo
- **Atalanta**: Elo 1787 → 1766; Liga (football-data-xg, 14 Sp.): xG 1.67:1.87/Sp., Elo-Erwartung +0.21; Europapokal (4 Sp.): xG-Residuum -0.27/Sp.; xG-Korrektur -21 Elo; Tempo ×1.03
- **Brighton**: Elo 1893 → 1898; Liga (football-data-xg, 14 Sp.): xG 1.86:1.40/Sp., Elo-Erwartung +0.26; Europapokal (4 Sp.): xG-Residuum -0.25/Sp.; xG-Korrektur +6 Elo; Tempo ×1.02
- **Monaco**: Elo 1799 → 1779; Liga (football-data-xg, 13 Sp.): xG 1.28:1.23/Sp., Elo-Erwartung +0.50; Europapokal (4 Sp.): xG-Residuum -0.13/Sp.; xG-Korrektur -20 Elo; Tempo ×0.95
- **Heart Of Midlothian**: Elo 1549 → 1564; Liga (matchpulse, 16 Sp.): xG 2.01:1.28/Sp., Elo-Erwartung +0.53; Europapokal (4 Sp.): xG-Residuum +0.43/Sp.; xG-Korrektur +14 Elo; Tempo ×1.00
- **Borac Banja Luka**: Elo 1491 → 1476; Europapokal (4 Sp.): xG-Residuum -0.63/Sp.; xG-Korrektur -15 Elo
- **Aarhus**: Elo 1610 → 1609; Liga (matchpulse, 17 Sp.): xG 1.68:1.43/Sp., Elo-Erwartung +0.24; Europapokal (4 Sp.): xG-Residuum -0.11/Sp.; xG-Korrektur -1 Elo; Tempo ×1.01
- **Twente**: Elo 1679 → 1727; Liga (matchpulse, 15 Sp.): xG 2.37:0.93/Sp., Elo-Erwartung +0.62; Europapokal (4 Sp.): xG-Residuum +1.02/Sp.; xG-Korrektur +48 Elo; Tempo ×1.00
- **HNK Hajduk Split**: Elo 1602 → 1600; Europapokal (4 Sp.): xG-Residuum -0.09/Sp.; xG-Korrektur -2 Elo
- **FC Nordsjaelland**: Elo 1634 → 1640; Liga (matchpulse, 17 Sp.): xG 2.01:1.21/Sp., Elo-Erwartung +0.38; Europapokal (4 Sp.): xG-Residuum -1.20/Sp.; xG-Korrektur +6 Elo; Tempo ×1.02
- **St. Truiden**: Elo 1628 → 1637; Liga (matchpulse, 13 Sp.): xG 1.86:1.63/Sp., Elo-Erwartung +0.08; Europapokal (4 Sp.): xG-Residuum +0.26/Sp.; xG-Korrektur +9 Elo; Tempo ×1.03
- **Ajax**: Elo 1729 → 1724; Liga (matchpulse, 14 Sp.): xG 2.02:1.30/Sp., Elo-Erwartung +0.93; Europapokal (4 Sp.): xG-Residuum +0.31/Sp.; xG-Korrektur -5 Elo; Tempo ×1.00
- **FC Thun**: Elo 1548 → 1529; Liga (matchpulse, 16 Sp.): xG 1.47:1.96/Sp., Elo-Erwartung +0.00; Europapokal (4 Sp.): xG-Residuum +0.27/Sp.; xG-Korrektur -19 Elo; Tempo ×1.01
- **Gent**: Elo 1636 → 1635; Liga (matchpulse, 13 Sp.): xG 1.32:1.06/Sp., Elo-Erwartung +0.13; Europapokal (4 Sp.): xG-Residuum -0.45/Sp.; xG-Korrektur -0 Elo; Tempo ×0.95
- **Mjallby AIF**: Elo 1506 → 1500; Liga (matchpulse, 30 Sp.): xG 1.38:1.63/Sp., Elo-Erwartung -0.03; Europapokal (4 Sp.): xG-Residuum +0.80/Sp.; xG-Korrektur -6 Elo; Tempo ×1.00
- **Pafos**: Elo 1580 → 1557; Europapokal (4 Sp.): xG-Residuum -0.94/Sp.; xG-Korrektur -23 Elo
- **Egnatia Rrogozhinë**: Elo 1432 → 1446; Europapokal (4 Sp.): xG-Residuum +0.58/Sp.; xG-Korrektur +14 Elo
- **Kauno Žalgiris**: Elo 1384 → 1400; Europapokal (4 Sp.): xG-Residuum +0.65/Sp.; xG-Korrektur +16 Elo

</details>

## Schattentest (gespeicherte Vorhersagen vor Anstoß)
- 142 Spiele ausgewertet, Log-Loss 1X2 Modell 0.956
- Gegen Pinnacle (142 Spiele): Modell 0.956 vs. Pinnacle 0.934 (kleiner = besser)
- Value-Wetten: 208, Ergebnis +1.64 Einheiten, ROI +0.8 %
- Kleine Stichproben schwanken stark – erst ab ~150 Spielen aussagekräftig.

## Methode (Kurzfassung)
Elo-Stärke (ClubElo, solange gesperrt eigene Fortschreibung ab letztem ClubElo-Stand) → Tormatrix (Poisson, Dixon-Coles). Torniveau, Steigung und Heimvorteil (getrennt für Heim-Favorit und Heim-Außenseiter) per Maximum Likelihood an Europapokal-Hauptrunden mit Vor-Spiel-Elo geschätzt, Qualifikation ausgeschlossen. xG-Korrektur: 50% des Residuums (xG-Differenz minus Elo-Erwartung) × n/(n+10), max. ±100 Elo. Tempo aus Liga-xG verschiebt nur Über/Unter. Annahmen (Prior, Anteile) sind im Code als Konstanten markiert und werden über den Schattentest überprüft.
