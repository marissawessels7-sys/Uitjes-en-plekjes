# Projectstatus — 15 december 2026

## Actueel
- Broncode v1.10 op main; HTML-blob fefcd9858164e13325c2b31bdeda938f25aa1fa1. Geen nieuwe broncodewijziging in de laatste gegevensfase.
- Webapp: https://marissawessels7-sys.github.io/Uitjes-en-plekjes/
- Repository: https://github.com/marissawessels7-sys/Uitjes-en-plekjes (openbaar). Geen privé-CSV, JSON, persoonlijke beoordelingen of vertrekgegevens publiceren.
- GPS alleen in tijdelijk geheugen; geen vast vertrekadres. CSV-batchimport, standaardbescherming van persoonlijke beoordelingen, strikte PDOK-adrescontrole, routeberekening zonder actuele verkeersdrukte.
- Live v1.10, kaart en JSON-herstel bevestigd op de telefoon. Na herstel 123 items, 70 plekken, 62 kaartposities. PDOK vond zes exacte matches zonder dienstfouten. Vorige browserexport: 123 items, 68 van 70 plekken met positie, privé opgeslagen. Laatste browserexport na eindherstel: 123 items, 71 van 71 plekken met positie.
- Nieuwe privé-eindcontroleset: 53 restaurantvermeldingen, 70 wandelroutes, 71 unieke groepen met 71 opgeslagen kaartposities. De twee ontbrekende oude adresgroepen bleken drie afzonderlijke wandelstartpunten; gekoppeld op routekleur en afstand, coördinaten uit gepubliceerde wandelstartpuntbronnen. 16 oude labels onderzocht: 6 adresvarianten onderbouwd, 10 exacte pins blijven onzeker. Geen oude punten gegokt of overschreven.
- Eindcontroleset staat privé in Drive onder Gegevens / Eindcontrole 2026-12-15. JSON, CSV's, kaartcontrole, verslag en testscript zijn geüpload en SHA-256 gecontroleerd. Eerdere gegevens en back-ups behouden. Nieuwe JSON is op de telefoon hersteld en via een nieuwe browserexport gecontroleerd. De exacte nieuwe browserexport is privé opgeslagen en SHA-256 geverifieerd.

## Afgerond en getest
- [x] Broncode en v1.10-back-ups opgeslagen; live Pages v1.10 bevestigd.
- [x] CSV-batchimport, bescherming persoonlijke velden, herimport en vervanging met 123 records getest.
- [x] Originele en nieuwe browser-JSON privé bewaard; eerder herstel live bevestigd.
- [x] Twee ontbrekende adresgroepen gecorrigeerd naar drie werkelijke startpunten in nieuwe private dataset.
- [x] Alle 16 oude adreslabels beoordeeld en bronverwijzingen privé vastgelegd.
- [x] Echte v1.10 JavaScript-functies getest met de laatste dataset: 123 unieke IDs en identiteiten, CSV 53/70, 71 groepen, JSON-cleanDB, 71/71 gesimuleerde reistijden in batches 25+25+21, alle 71 navigatielinks, wandel-/eet-/afstand-/reistijdfilters, null-antwoorden, HTTP-fout, geen permanente GPS of reistijden.

## Nog te bevestigen
- [x] Laatste JSON-herstel op eigen telefoon: 123 items, 71 unieke adresgroepen, 71 opgeslagen kaartposities; 123 unieke IDs, geen ontbrekende posities of verschillen tussen raw- en geo-coördinaten. Vergeleken met vorige browserexport: alleen 11 startpuntvelden en 17 coördinaatparen gewijzigd; instellingen, favorieten en overige velden gelijk. 70 geolabels zijn generiek (Bestemming uit CSV); oorspronkelijke bronlabels blijven in vorige privéback-up en kaartcontrole.
- [ ] Tien oude restaurantpins exact verifiëren (huisletter, huisnummerreeks of postcodeconflict). De kaartcontrolelijst staat privé in de eindcontroleset. Onderbouwde adresvarianten betekenen niet dat iedere pin onafhankelijk opnieuw is gemeten.
- [ ] Werkelijke OSRM-reistijden en openen van Google Maps op telefoon bevestigen. Route-API en PDOK vanuit deze uitvoeromgeving niet bereikbaar; Chromium blokkeert de lokale testpagina. Gesimuleerde tests zijn geen bewijs van werkelijke reistijden. Live PDOK en kaart zijn wel eerder bevestigd.
- [ ] ABC-beoordeling niet eenduidig aan vestiging toe te wijzen; niet zonder bevestiging wijzigen.

## Uitgesteld door eigenaar
Eetprofiel, resterende eetkeuzes en menuonderzoek. Niet wijzigen totdat de eigenaar dit hervat.

## Bewijs en grenzen
Geen privédata gepubliceerd. Exacte locatiebron van een oude pin niet afleiden uit alleen een vergelijkbaar adres. Onbekende kopieën en Git-caches kunnen niet gegarandeerd opgeschoond worden. Werk STATUS.md na nieuwe bevestigde resultaten bij en synchroniseer documentatie. Bewaar eerdere back-ups als herstelmogelijkheid.
