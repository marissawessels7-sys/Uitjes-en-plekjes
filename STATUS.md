# Projectstatus — 15 december 2026

## Actueel
- Broncode v1.10 op main; HTML-blob fefcd9858164e13325c2b31bdeda938f25aa1fa1.
- Webapp: https://marissawessels7-sys.github.io/Uitjes-en-plekjes/
- Repository: https://github.com/marissawessels7-sys/Uitjes-en-plekjes (openbaar).
- GPS alleen in tijdelijk geheugen, geen vast vertrekadres, CSV-merge en export, automatische herberekening, strikte PDOK-adrescontrole.
- 53 restaurantvermeldingen en 70 wandelroutes in de private dataset; 14 unieke wandelstartpunten en 52 restaurantadressen missen opgeslagen coördinaten.
- Actuele v1.10-broncodeback-up en privéback-up op Drive opgeslagen en SHA-256 gecontroleerd. De privéback-up bevat de 123 CSV-records, geen actuele browser-JSON.
- Actuele CSV's staan in Gegevens; negen overdrachtsbestanden in Documentatie. Vijf vervangen oude bestanden zijn naar de Drive-prullenbak verplaatst; definitieve verwijdering en onbekende kopieën niet bevestigd.

## Open taken in volgorde
- [ ] Werkelijke PDOK-coördinaten aanvullen, alleen exacte matches; bestaande gecorrigeerde punten behouden.
- [x] Live Pages v1.10, kaart en GPS-locatie bevestigd via gebruikersscreenshots.
- [ ] Werkelijke reistijden en routeplanner controleren.
- [ ] Mobiele eindtest en migratie van echte browsergegevens, inclusief export/herstel.
- [x] Nieuwe v1.9 CSV/broncode-back-up maken, integriteit en upload verifiëren; vijf vervangen oude bestanden naar de prullenbak verplaatsen.
- [ ] Werkelijke browser-JSON exporteren en veilig testen; alleen mogelijk met toegang tot de gebruikersbrowser.
- [x] CSV-workflow: meerdere bestanden tegelijk importeren en persoonlijke gegevens standaard beschermen; volledige importlogica met 123 records getest.
- [x] v1.10-broncodeback-up en privéback-up op Drive gemaakt en SHA-256 geverifieerd.
- [x] Negen documentatiebestanden op Drive gesynchroniseerd vóór deze statusupdate.

## Uitgesteld door eigenaar
Eetprofiel, resterende eetkeuzes en menuonderzoek. Niet wijzigen totdat de eigenaar dit hervat.

## Bewijs en grenzen
Eerdere tests: gesimuleerde GPS/OSRM, import/herimport van 123 records, privacy-export, adresvergelijking en JavaScript-syntaxis. Chromium-test op mobiele breedte en import/herimport van 123 records eerder geslaagd. Geen volledige live mobiele verificatie. Geen letterlijk huisadres gevonden in onderzochte versies; onbekende kopieën en Git-caches zijn niet gegarandeerd opgeschoond. Geen coördinaten gokken. Werk STATUS.md na iedere fase bij.

V1.10: tests van de importfuncties met de actuele 123 CSV-records geslaagd, inclusief herimport, vervangen, favorieten, bezoekstatus, behoud 15 routecoördinaten en JSON-serialisatie. Geen volledige live browserinterface- of hersteltest.

Live Pages en PDOK opnieuw geprobeerd op 15 december 2026: niet toegankelijk vanuit de webtool. Geen push-workflowruns teruggegeven voor de v1.10-codecommit. Dit bewijst niet dat de website offline is. Werkelijke bestemmingscoördinaten en mobiele eindtest blijven open.

## Mobiele verificatie — 15 december 2026
Gebruikersscreenshots tonen live v1.10, actuele GPS-locatie, geladen Leaflet-kaart en nieuwe CSV-interface. Lokale browser: 122 items, 69 plekken, 64 op kaart, 5 zonder kaartpositie. Drive-CSV's bevatten 123 records en minder coördinaten. Eerst echte browser-JSON veiligstellen en vergelijken; geen vervangende import uitvoeren. Routeberekening en adreszoekresultaat nog niet bevestigd.
