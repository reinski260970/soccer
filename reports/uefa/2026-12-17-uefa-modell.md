# UEFA-Club v1.1 – Champions League · Europa League · Conference League
Stand 17.12.2026 12:53 (Wien), Spiele 17.12. bis 19.12.2026

## Datenbasis
- Elo: ClubElo live (591 Teams zugeordnet)
- Ergebnisbasis: 41184 Spiele aus 64 Ligen + Europapokal (API-Football, seit 2024), 1159 Teams
- Ligen ohne ClubElo-Anker über Europapokal-Ergebnisse eingeordnet: Dnipro-1 (-185 Elo, 2 Sp.), Gibraltar (-350 Elo, 51 Sp.), Hungary (-120 Elo, 4 Sp.), Iceland (-115 Elo, 4 Sp.), San-Marino (-465 Elo, 28 Sp.)
- Kalibrierung (Vor-Spiel-Elo, nur Ligaphase und K.-o.-Runde): 933 Spiele, 762 Quali-/Play-off-Spiele ausgeschlossen → 1.41 Tore je Team bei Gleichstand, Steigung 0.833 (fest an ClubElo-Siegerwartung, 171 Elo ≈ 1 Tor)
- Heimvorteil: Heimteam favorisiert 52 Elo, Heimteam Außenseiter 76 Elo (reiner Fit 50 / 80, Tore 1.42; Richtung Prior geschrumpft)
- xG: Liga-xG für 21 Teams, Europapokal-xG aus 294 Spielen

| Wettbewerb | Spiele | Tore/Spiel ist | Modell (vor Faktor) | Torfaktor | Heimsiege |
|---|---|---|---|---|---|
| Champions League | 297 | 3.54 | 3.01 | ×1.115 | 50 % |
| Conference League | 339 | 2.64 | 3.01 | ×0.915 | 48 % |
| Europa League | 297 | 2.86 | 2.97 | ×0.975 | 47 % |

| Kalibrierungsprobe | Spiele | Heimsiege ist | Modell |
|---|---|---|---|
| Heimteam favorisiert | 454 | 65.9 % | 62.0 % |
| Heimteam Außenseiter | 476 | 31.5 % | 30.3 % |

## Value-Kandidaten (Bet365)
| Anstoß | Spiel | Markt | Modell | Pinnacle | Quote | Edge |
|---|---|---|---|---|---|---|
| Do 17.12. 21:00 | FC Nordsjaelland – KuPS | 2 | 12 % | 5 % | 21.00 | +148.9 % |
| Do 17.12. 21:00 | FC Nordsjaelland – KuPS | X | 20 % | 9 % | 8.50 | +67.3 % |
| Do 17.12. 21:00 | Ajax – Getafe | 2 | 22 % | 14 % | 6.00 | +33.8 % |
| Do 17.12. 21:00 | Ajax – Getafe | X | 26 % | 19 % | 5.00 | +30.6 % |
| Do 17.12. 21:00 | Twente – Kairat Almaty | U2.5 | 38 % | 27 % | 3.40 | +28.4 % |
| Do 17.12. 21:00 | FC Lugano – St. Truiden | U2.5 | 51 % | 37 % | 2.50 | +28.1 % |
| Do 17.12. 21:00 | Gent – Brann | U2.5 | 52 % | 39 % | 2.40 | +23.7 % |
| Do 17.12. 21:00 | CSKA Sofia – FC Thun | 2 | 26 % | 20 % | 4.75 | +23.7 % |
| Do 17.12. 21:00 | CSKA Sofia – FC Thun | U2.5 | 51 % | 38 % | 2.40 | +23.3 % |
| Do 17.12. 21:00 | Pafos – Heart Of Midlothian | U2.5 | 52 % | 39 % | 2.35 | +22.4 % |
| Do 17.12. 21:00 | Borac Banja Luka – Riga | U2.5 | 52 % | 39 % | 2.35 | +22.1 % |
| Do 17.12. 21:00 | Inter Club d'Escaldes – Aarhus | 1 | 19 % | 16 % | 6.25 | +19.0 % |
| Do 17.12. 21:00 | Twente – Kairat Almaty | 2 | 7 % | 6 % | 17.00 | +15.4 % |
| Do 17.12. 21:00 | Inter Club d'Escaldes – Aarhus | U2.5 | 49 % | 39 % | 2.35 | +14.9 % |
| Do 17.12. 21:00 | FK Crvena Zvezda – Trabzonspor | U2.5 | 51 % | 41 % | 2.25 | +13.9 % |
| Do 17.12. 21:00 | CSKA Sofia – FC Thun | X | 27 % | 23 % | 4.20 | +12.1 % |
| Do 17.12. 21:00 | Inter Club d'Escaldes – Aarhus | X | 24 % | 20 % | 4.50 | +9.1 % |
| Do 17.12. 21:00 | Atalanta – Mjallby AIF | U2.5 | 35 % | 29 % | 3.10 | +9.0 % |
| Do 17.12. 21:00 | FC Midtjylland – HNK Hajduk Split | 2 | 19 % | 17 % | 5.75 | +8.7 % |
| Do 17.12. 21:00 | Pafos – Heart Of Midlothian | 1 | 43 % | 39 % | 2.45 | +6.0 % |
| Do 17.12. 21:00 | SC Braga – Egnatia Rrogozhinë | X | 16 % | 15 % | 6.50 | +5.3 % |

Prüfen (Modell weicht stark vom Markt ab – meist fehlt Info zu Kader/Rotation):
- Ajax – Getafe: U2.5 Modell 52 % vs. Pinnacle 37 %
- FC Nordsjaelland – KuPS: U2.5 Modell 44 % vs. Pinnacle 28 %

## Conference League
| Anstoß | Spiel | Elo (xG-korr.) | erw. Tore | 1 | X | 2 | Ü2.5 | BTTS | Pinnacle 1/X/2 |
|---|---|---|---|---|---|---|---|---|---|
| Do 17.12. 21:00 | Monaco – Lincoln Red Imps FC | 1774 : 1307 | 3.71 : 0.43 | 93 % | 6 % | 2 % | 78 % | 34 % | – |
| Do 17.12. 21:00 | Ajax – Getafe | 1719 : 1650 | 1.61 : 0.97 | 52 % | 26 % | 22 % | 48 % | 50 % | 67 % / 19 % / 14 % |
| Do 17.12. 21:00 | SC Braga – Egnatia Rrogozhinë | 1700 : 1444 | 2.43 : 0.68 | 76 % | 16 % | 8 % | 60 % | 45 % | 78 % / 15 % / 7 % |
| Do 17.12. 21:00 | FC Midtjylland – HNK Hajduk Split | 1692 : 1588 | 1.78 : 0.93 | 57 % | 24 % | 19 % | 51 % | 51 % | 62 % / 21 % / 17 % |
| Do 17.12. 21:00 | FC Nordsjaelland – KuPS | 1657 : 1465 | 2.15 : 0.78 | 68 % | 20 % | 12 % | 56 % | 48 % | 86 % / 9 % / 5 % |
| Do 17.12. 21:00 | Twente – Kairat Almaty | 1721 : 1440 | 2.57 : 0.64 | 79 % | 15 % | 7 % | 62 % | 44 % | 83 % / 11 % / 6 % |
| Do 17.12. 21:00 | Atalanta – Mjallby AIF | 1782 : 1487 | 2.70 : 0.64 | 80 % | 13 % | 6 % | 65 % | 44 % | 81 % / 12 % / 7 % |
| Do 17.12. 21:00 | FK Crvena Zvezda – Trabzonspor | 1690 : 1708 | 1.48 : 1.17 | 44 % | 27 % | 29 % | 49 % | 54 % | 43 % / 26 % / 31 % |
| Do 17.12. 21:00 | FC Lugano – St. Truiden | 1639 : 1648 | 1.50 : 1.13 | 45 % | 27 % | 28 % | 49 % | 53 % | 44 % / 26 % / 30 % |
| Do 17.12. 21:00 | Panathinaikos – Brighton | 1718 : 1900 | 1.05 : 1.62 | 24 % | 26 % | 50 % | 50 % | 53 % | 23 % / 26 % / 52 % |
| Do 17.12. 21:00 | Gent – Brann | 1637 : 1556 | 1.66 : 0.95 | 53 % | 26 % | 21 % | 48 % | 50 % | 54 % / 24 % / 22 % |
| Do 17.12. 21:00 | Universitatea Craiova – FC Copenhagen | 1612 : 1658 | 1.35 : 1.18 | 40 % | 28 % | 32 % | 46 % | 52 % | 40 % / 28 % / 32 % |
| Do 17.12. 21:00 | CSKA Sofia – FC Thun | 1556 : 1522 | 1.54 : 1.08 | 47 % | 27 % | 26 % | 49 % | 52 % | 57 % / 23 % / 20 % |
| Do 17.12. 21:00 | FK Jablonec – FC Iberia 1999 | 1586 : 1389 | 2.16 : 0.77 | 69 % | 20 % | 12 % | 56 % | 48 % | 66 % / 21 % / 14 % |
| Do 17.12. 21:00 | Inter Club d'Escaldes – Aarhus | 1387 : 1617 | 0.94 : 1.78 | 19 % | 24 % | 57 % | 51 % | 51 % | 16 % / 20 % / 64 % |
| Do 17.12. 21:00 | Borac Banja Luka – Riga | 1474 : 1490 | 1.46 : 1.14 | 44 % | 27 % | 29 % | 48 % | 53 % | 49 % / 25 % / 26 % |
| Do 17.12. 21:00 | Pafos – Heart Of Midlothian | 1560 : 1581 | 1.44 : 1.15 | 43 % | 27 % | 29 % | 48 % | 53 % | 39 % / 25 % / 36 % |
| Do 17.12. 21:00 | Kauno Žalgiris – SC Freiburg | 1399 : 1819 | 0.61 : 2.57 | 6 % | 14 % | 79 % | 62 % | 43 % | 7 % / 15 % / 77 % |

<details><summary>Herleitung je Team</summary>

- **Monaco**: Elo 1797 → 1774; Liga (football-data-xg, 14 Sp.): xG 1.30:1.34/Sp., Elo-Erwartung +0.46; Europapokal (5 Sp.): xG-Residuum -0.16/Sp.; xG-Korrektur -23 Elo; Tempo ×0.96
- **Lincoln Red Imps FC**: Elo 1338 → 1307; Europapokal (5 Sp.): xG-Residuum -1.09/Sp.; xG-Korrektur -31 Elo
- **Ajax**: Elo 1723 → 1719; Liga (matchpulse, 15 Sp.): xG 2.05:1.28/Sp., Elo-Erwartung +0.89; Europapokal (5 Sp.): xG-Residuum +0.06/Sp.; xG-Korrektur -4 Elo; Tempo ×1.00
- **Getafe**: Elo 1653 → 1650; Liga (football-data-xg, 16 Sp.): xG 0.74:1.64/Sp., Elo-Erwartung -0.63; Europapokal (5 Sp.): xG-Residuum +0.68/Sp.; xG-Korrektur -3 Elo; Tempo ×0.94
- **SC Braga**: Elo 1704 → 1700; Liga (matchpulse, 14 Sp.): xG 1.48:1.03/Sp., Elo-Erwartung +0.58; Europapokal (5 Sp.): xG-Residuum +0.05/Sp.; xG-Korrektur -5 Elo; Tempo ×0.99
- **Egnatia Rrogozhinë**: Elo 1432 → 1444; Europapokal (5 Sp.): xG-Residuum +0.44/Sp.; xG-Korrektur +13 Elo
- **FC Midtjylland**: Elo 1714 → 1692; Liga (matchpulse, 17 Sp.): xG 1.70:1.26/Sp., Elo-Erwartung +0.83; Europapokal (5 Sp.): xG-Residuum -0.38/Sp.; xG-Korrektur -23 Elo; Tempo ×0.99
- **HNK Hajduk Split**: Elo 1602 → 1588; Europapokal (5 Sp.): xG-Residuum -0.51/Sp.; xG-Korrektur -14 Elo
- **FC Nordsjaelland**: Elo 1647 → 1657; Liga (matchpulse, 17 Sp.): xG 2.01:1.21/Sp., Elo-Erwartung +0.42; Europapokal (5 Sp.): xG-Residuum -0.52/Sp.; xG-Korrektur +10 Elo; Tempo ×1.02
- **KuPS**: Elo 1468 → 1465; Europapokal (5 Sp.): xG-Residuum -0.11/Sp.; xG-Korrektur -3 Elo
- **Twente**: Elo 1673 → 1721; Liga (matchpulse, 15 Sp.): xG 2.36:0.92/Sp., Elo-Erwartung +0.59; Europapokal (5 Sp.): xG-Residuum +0.78/Sp.; xG-Korrektur +48 Elo; Tempo ×1.00
- **Kairat Almaty**: Elo 1444 → 1440; Europapokal (5 Sp.): xG-Residuum -0.14/Sp.; xG-Korrektur -4 Elo
- **Atalanta**: Elo 1796 → 1782; Liga (football-data-xg, 15 Sp.): xG 1.75:1.81/Sp., Elo-Erwartung +0.24; Europapokal (5 Sp.): xG-Residuum -0.10/Sp.; xG-Korrektur -15 Elo; Tempo ×1.04
- **Mjallby AIF**: Elo 1500 → 1487; Liga (matchpulse, 30 Sp.): xG 1.38:1.63/Sp., Elo-Erwartung +0.07; Europapokal (5 Sp.): xG-Residuum +0.56/Sp.; xG-Korrektur -13 Elo; Tempo ×1.00
- **FK Crvena Zvezda**: Elo 1677 → 1690; Europapokal (5 Sp.): xG-Residuum +0.46/Sp.; xG-Korrektur +13 Elo
- **Trabzonspor**: Elo 1714 → 1708; Liga (matchpulse, 15 Sp.): xG 1.88:1.51/Sp., Elo-Erwartung +0.52; Europapokal (5 Sp.): xG-Residuum +0.04/Sp.; xG-Korrektur -6 Elo; Tempo ×1.04
- **FC Lugano**: Elo 1662 → 1639; Liga (matchpulse, 17 Sp.): xG 1.90:1.36/Sp., Elo-Erwartung +0.68; Europapokal (5 Sp.): xG-Residuum -1.24/Sp.; xG-Korrektur -23 Elo; Tempo ×0.99
- **St. Truiden**: Elo 1635 → 1648; Liga (matchpulse, 14 Sp.): xG 1.83:1.56/Sp., Elo-Erwartung +0.11; Europapokal (5 Sp.): xG-Residuum +0.40/Sp.; xG-Korrektur +12 Elo; Tempo ×1.03
- **Panathinaikos**: Elo 1684 → 1718; Liga (football-data-xg, 14 Sp.): xG 2.18:0.76/Sp., Elo-Erwartung +0.89; Europapokal (5 Sp.): xG-Residuum +0.80/Sp.; xG-Korrektur +34 Elo; Tempo ×1.01
- **Brighton**: Elo 1890 → 1900; Liga (football-data-xg, 15 Sp.): xG 1.87:1.35/Sp., Elo-Erwartung +0.26; Europapokal (5 Sp.): xG-Residuum -0.09/Sp.; xG-Korrektur +10 Elo; Tempo ×1.02
- **Gent**: Elo 1641 → 1637; Liga (matchpulse, 14 Sp.): xG 1.28:1.08/Sp., Elo-Erwartung +0.15; Europapokal (5 Sp.): xG-Residuum -0.40/Sp.; xG-Korrektur -4 Elo; Tempo ×0.94
- **Brann**: Elo 1566 → 1556; Liga (matchpulse, 30 Sp.): xG 1.67:1.67/Sp., Elo-Erwartung +0.19; Europapokal (5 Sp.): xG-Residuum +0.07/Sp.; xG-Korrektur -10 Elo; Tempo ×1.01
- **Universitatea Craiova**: Elo 1616 → 1612; Europapokal (5 Sp.): xG-Residuum -0.13/Sp.; xG-Korrektur -4 Elo
- **FC Copenhagen**: Elo 1671 → 1658; Liga (matchpulse, 17 Sp.): xG 1.52:1.10/Sp., Elo-Erwartung +0.57; Europapokal (5 Sp.): xG-Residuum -0.49/Sp.; xG-Korrektur -13 Elo; Tempo ×0.96
- **CSKA Sofia**: Elo 1528 → 1556; Europapokal (5 Sp.): xG-Residuum +0.96/Sp.; xG-Korrektur +27 Elo
- **FC Thun**: Elo 1540 → 1522; Liga (matchpulse, 17 Sp.): xG 1.45:1.97/Sp., Elo-Erwartung -0.05; Europapokal (5 Sp.): xG-Residuum +0.25/Sp.; xG-Korrektur -18 Elo; Tempo ×1.00
- **FK Jablonec**: Elo 1552 → 1586; Europapokal (5 Sp.): xG-Residuum +1.22/Sp.; xG-Korrektur +35 Elo
- **FC Iberia 1999**: Elo 1383 → 1389; Europapokal (5 Sp.): xG-Residuum +0.21/Sp.; xG-Korrektur +6 Elo
- **Inter Club d'Escaldes**: Elo 1405 → 1387; Europapokal (5 Sp.): xG-Residuum -0.63/Sp.; xG-Korrektur -18 Elo
- **Aarhus**: Elo 1618 → 1617; Liga (matchpulse, 17 Sp.): xG 1.68:1.43/Sp., Elo-Erwartung +0.25; Europapokal (5 Sp.): xG-Residuum -0.02/Sp.; xG-Korrektur -0 Elo; Tempo ×1.01
- **Borac Banja Luka**: Elo 1491 → 1474; Europapokal (5 Sp.): xG-Residuum -0.61/Sp.; xG-Korrektur -17 Elo
- **Riga**: Elo 1499 → 1490; Europapokal (5 Sp.): xG-Residuum -0.33/Sp.; xG-Korrektur -9 Elo
- **Pafos**: Elo 1580 → 1560; Europapokal (5 Sp.): xG-Residuum -0.68/Sp.; xG-Korrektur -19 Elo
- **Heart Of Midlothian**: Elo 1571 → 1581; Liga (matchpulse, 17 Sp.): xG 1.98:1.25/Sp., Elo-Erwartung +0.63; Europapokal (5 Sp.): xG-Residuum +0.41/Sp.; xG-Korrektur +10 Elo; Tempo ×1.00
- **Kauno Žalgiris**: Elo 1384 → 1399; Europapokal (5 Sp.): xG-Residuum +0.52/Sp.; xG-Korrektur +15 Elo
- **SC Freiburg**: Elo 1811 → 1819; Liga (matchpulse, 13 Sp.): xG 1.75:1.14/Sp., Elo-Erwartung +0.30; Europapokal (5 Sp.): xG-Residuum -0.30/Sp.; xG-Korrektur +8 Elo; Tempo ×0.95

</details>

## Schattentest (gespeicherte Vorhersagen vor Anstoß)
- 196 Spiele ausgewertet, Log-Loss 1X2 Modell 0.967
- Gegen Pinnacle (196 Spiele): Modell 0.967 vs. Pinnacle 0.946 (kleiner = besser)
- Value-Wetten: 280, Ergebnis -5.79 Einheiten, ROI -2.1 %
- Kleine Stichproben schwanken stark – erst ab ~150 Spielen aussagekräftig.

## Methode (Kurzfassung)
Elo-Stärke (ClubElo, solange gesperrt eigene Fortschreibung ab letztem ClubElo-Stand) → Tormatrix (Poisson, Dixon-Coles). Torniveau, Steigung und Heimvorteil (getrennt für Heim-Favorit und Heim-Außenseiter) per Maximum Likelihood an Europapokal-Hauptrunden mit Vor-Spiel-Elo geschätzt, Qualifikation ausgeschlossen. xG-Korrektur: 50% des Residuums (xG-Differenz minus Elo-Erwartung) × n/(n+10), max. ±100 Elo. Tempo aus Liga-xG verschiebt nur Über/Unter. Annahmen (Prior, Anteile) sind im Code als Konstanten markiert und werden über den Schattentest überprüft.
