# Projectstatus — 15 december 2026

## Actueel
- Broncode v1.9 op main; HTML-blob 5734d9b09c2f8c7fd930d7dc2f1187c0fe41fcea.
- Webapp: https://marissawessels7-sys.github.io/Uitjes-en-plekjes/
- Repository: https://github.com/marissawessels7-sys/Uitjes-en-plekjes (openbaar).
- GPS alleen in tijdelijk geheugen, geen vast vertrekadres, CSV-merge en export, automatische herberekening, strikte PDOK-adrescontrole.
- 53 restaurantvermeldingen en 70 wandelroutes in de private dataset; 14 unieke wandelstartpunten en 52 restaurantadressen missen opgeslagen coördinaten.
- Actuele v1.9-broncodeback-up en privéback-up op Drive opgeslagen en SHA-256 gecontroleerd. De privéback-up bevat de 123 CSV-records, geen actuele browser-JSON.
- Actuele CSV's staan in Gegevens; negen overdrachtsbestanden in Documentatie. Vijf vervangen oude bestanden zijn naar de Drive-prullenbak verplaatst; definitieve verwijdering en onbekende kopieën niet bevestigd.

## Open taken in volgorde
- [ ] Werkelijke PDOK-coördinaten aanvullen, alleen exacte matches; bestaande gecorrigeerde punten behouden.
- [ ] Live Pages-deployment, kaart en routeplanner controleren.
- [ ] Mobiele eindtest en migratie van echte browsergegevens, inclusief export/herstel.
- [x] Nieuwe v1.9 CSV/broncode-back-up maken, integriteit en upload verifiëren; vijf vervangen oude bestanden naar de prullenbak verplaatsen.
- [ ] Werkelijke browser-JSON exporteren en veilig testen; alleen mogelijk met toegang tot de gebruikersbrowser.
- [ ] CSV-workflow verbeteren zonder private gegevens openbaar te maken.

## Uitgesteld door eigenaar
Eetprofiel, resterende eetkeuzes en menuonderzoek. Niet wijzigen totdat de eigenaar dit hervat.

## Bewijs en grenzen
Eerdere tests: gesimuleerde GPS/OSRM, import/herimport van 123 records, privacy-export, adresvergelijking en JavaScript-syntaxis. Chromium-test op mobiele breedte en import/herimport van 123 records eerder geslaagd. Geen volledige live mobiele verificatie. Geen letterlijk huisadres gevonden in onderzochte versies; onbekende kopieën en Git-caches zijn niet gegarandeerd opgeschoond. Geen coördinaten gokken. Werk STATUS.md na iedere fase bij.
