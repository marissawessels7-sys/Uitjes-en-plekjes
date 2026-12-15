# Projectstatus — 15 december 2026

## Actueel
- Broncode v1.11 op main; commit ad9ac11eeab7dbb2fb5d32804e3bd16ad12ce119, HTML-blob 478970ab25e14b25600b0c5b2e366532d760f731. Code na publicatie teruggelezen. Live Pages v1.11 niet onafhankelijk bevestigd; eerder v1.10 wel live bevestigd.
- Webapp: https://marissawessels7-sys.github.io/Uitjes-en-plekjes/
- Repository: https://github.com/marissawessels7-sys/Uitjes-en-plekjes (openbaar). Geen privé-CSV, JSON, persoonlijke beoordelingen of vertrekgegevens publiceren.
- Laatste echte browserexport na eindherstel: 123 unieke records, 53 restaurantvermeldingen op 52 adressen, 70 wandelroutes op 19 startpunten, 71/71 kaartposities, geen dubbele IDs. Drie gecorrigeerde wandelstartpunten en alle persoonlijke gegevens/instellingen behouden. Werkelijke browserexport privé opgeslagen en SHA-256 gecontroleerd.
- v1.11 repareert onbedoeld overschrijven van kaartbronlabels bij opstarten, behoudt labels bij identieke CSV-coördinaten, synchroniseert positievelden bij handmatige of PDOK-correctie en biedt per restaurant een veilige exacte adrescontrole. Geen appdata op afstand gewijzigd. De app hoeft niet opnieuw geïmporteerd te worden.
- Aanvullende beoordeling 16 oude labels: zeven adresvarianten ondersteund, één onafhankelijk restaurantpunt op circa 5 m van bestaande pin, acht onvoldoende onderbouwd. Geen oude pin verplaatst. Ook de ondersteunde varianten zijn niet allemaal onafhankelijk exact geverifieerd. Privécontrole bevat bronlinks.
- In Drive onder Back-ups / v1.11 - 2026-12-15 staan gecontroleerde broncode, testscript/resultaten, aanvullende kaartcontrole en een aparte JSON met 67 teruggehaalde bronlabels en 3 bronlabels voor de gecorrigeerde wandelstartpunten. De JSON verandert geen items, coördinaten of instellingen; de echte browserexport blijft intact. Geen verplichte import. Actuele CSV's staan in Gegevens / Eindcontrole 2026-12-15.

## Afgerond en getest
- [x] Herstel en nieuwe export op de eigen telefoon bevestigd. Alle 71 locaties hebben een positie; PDOK werkte eerder op de telefoon.
- [x] Broncode v1.11 gepubliceerd en teruggelezen; 15 regressiechecks geslaagd op werkelijke JavaScript-functies met de 123 records en gesimuleerde diensten. Behoud labels, bescherming handmatige punten, exacte match/geen match/weigeren/accepteren/dienstfout, 71 reistijden (25+25+21), alle 71 navigatielinks, filters, null-duur, foutmelding en privacy van vertrekgegevens gecontroleerd.
- [x] Private bronlabels hersteld in aparte back-up, zonder coördinaatwijziging. SHA-256 van vijf nieuwe bestanden op Drive bevestigd.
- [x] Alle 16 oude adreslabels onderzocht en aanvullende bronnen privé opgeslagen.

## Nog te bevestigen, niet automatisch invullen
- [ ] Live Pages v1.11, werkelijke OSRM-reistijden en openen Google Maps op eigen telefoon. Directe PDOK- en OSRM-aanvragen vanuit uitvoeromgeving niet toegankelijk; lokale browser eerder geblokkeerd. Gesimuleerde tests zijn geen bewijs van werkelijke route-uitkomsten. Geen nieuwe reis- of GPS-data verzonnen.
- [ ] Acht nog onvoldoende onderbouwde restaurantpins en eventuele exacte verschillen bij ondersteunde adresvarianten. Gebruik de nieuwe knop Adres controleren bij gewenste locaties; geen match laat bestaande pin intact. Geen automatische overschrijving bij afwijking.
- [ ] ABC-beoordeling niet eenduidig aan vestiging toe te wijzen; alleen eigenaar kan persoonlijke ervaring bevestigen.

## Uitgesteld door eigenaar
Eetprofiel, resterende eetkeuzes en menuonderzoek. Niet wijzigen totdat de eigenaar dit hervat.

## Bewijs en grenzen
GPS en reistijden blijven in tijdelijk geheugen. Geen privédata gepubliceerd. Exacte coördinaten niet afleiden uit alleen een vergelijkbaar adres. Bewaar eerdere back-ups. Werk STATUS.md na nieuwe bevestigde resultaten bij en synchroniseer documentatie.
