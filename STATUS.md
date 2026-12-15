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

## Uitbreiding wandelroutes Twente — 15 december 2026
- De gevraagde interactieve Routemaker-planner is niet uitleesbaar vanuit de uitvoeromgeving (webfout en DNS-fout); ook de geteste GPX-downloads zijn niet toegankelijk. De officiële beheerder Routenetwerken Twente verwijst naar de afzonderlijke Visit Twente-routepagina's voor kant-en-klare wandelroutes. Deze zijn als alternatief gebruikt, geen volledige inventarisatie van alle gekleurde netwerklussen.
- 37 nieuwe routevermeldingen met bronlinks, gepubliceerde afstanden, markering indien bekend en startomschrijving gevonden, waaronder één expliciet beschreven verkorte variant. 29 zijn maximaal 15 km; acht zijn langer. Eén route met gemelde onbegaanbare delen is apart gezet. Bronlooptijd indien beschikbaar afzonderlijk bewaard; app-looptijd berekend met bestaande conventie 5 km/u.
- Privé in Gegevens / Uitbreiding Twente 2026-12-15: toevoeg-CSV (37), volledig uitgebreid wandelbestand (107), controlelijst (1), testscript en resultaten. SHA-256 en privacy van de CSV's bevestigd. De eerdere bestanden blijven behouden.
- Werkelijke v1.11-importfuncties getest met de laatste dataset: 37 toegevoegd, nul bestaande wijzigingen, herimport 37 overgeslagen. Volledig wandelbestand in toevoegmodus: 37 toegevoegd, 70 overgeslagen. Alle oorspronkelijke 123 records, 71 kaartposities en instellingen behouden; totaal na import 160 records, 107 wandelroutes en 103 adresgroepen. Geen nieuwe coördinaten verzonnen.
- [ ] Eigenaar importeert alleen Twente_nieuwe_routes.csv in toevoegmodus. Browsergegevens zijn nog niet op afstand aangepast. 32 nieuwe startlocaties missen exacte coördinaten; 10 routevermeldingen hebben een gecontroleerde volledige postcode, overige postcodes/startlocaties verder controleren. PDOK exact adreszoeken of handmatige geverifieerde pin. Geen volledige controle van de oude 70 routes via de niet-toegankelijke planner bevestigd.

## Regionale uitbreiding gemarkeerde wandelroutes, 15 december 2026
- De zoekopdracht gebruikt vijf vertrekgebieden; een route moet minimaal aan een van de gewenste autorijtijdlimieten voldoen. De routeplanner en directe OSRM-aanvragen waren niet toegankelijk. Alle 133 nieuwe routes zijn daarom een geografische voorselectie, geen bevestigde autorijtijdselectie; de CSV vermeldt dit expliciet. De interactieve Routemaker-inventaris is niet compleet gecontroleerd.
- 133 nieuwe gemarkeerde routes op 43 startlocaties, 131 routes op 41 locaties met gepubliceerde startcoördinaten. Drie eerder ontbrekende coördinaatparen toegevoegd aan de Twente-set. 240 wandelroutes in de samengestelde private dataset, 204 met coördinaten, 36 zonder (31 adresgroepen). Eerdere 37 Twente-routes bewaard, niet opnieuw aan de strengere rijtijdcriteria getoetst.
- Privé in Gegevens / Gemarkeerde routes regio 2026-12-15: nieuwe routes, volledig bestand, gecombineerde aanvullingen, afzonderlijke coördinaatcorrecties en ontbrekende-coördinatenlijst. Vijf CSV's gecontroleerd op SHA-256 en privacy. Originele bestanden behouden.
- Werkelijke v1.11-importfuncties getest: 133 nieuwe routes toegevoegd, 123 bestaande records en kaartposities ongewijzigd, herimport zonder duplicaten. Gecombineerde aanvulling 170 nieuwe routes getest; drie coördinaatcorrecties via merge getest; JSON-persistentie geslaagd. Browser niet op afstand aangepast. Import van de kandidaten is nog geen bevestiging van rijtijden. Indien eerdere Twente-routes al zijn geïmporteerd, alleen de drie coördinaatcorrecties in samenvoegmodus toepassen, met persoonlijke gegevens beschermen.
- Open: individuele autorijtijdtoets op alle vijf vertrekgebieden; exacte coördinaten van 31 resterende adresgroepen; volledige regionale dekking niet bewezen. Geen verzonnen GPS of rijtijden. Geen wijzigingen in eetprofiel of restaurantgegevens.
