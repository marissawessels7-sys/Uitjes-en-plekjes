# Testplan

## Bij iedere wijziging
- Controleer JavaScript-syntaxis, consolefouten en bestaande functies; gebruik een tijdelijke testbrowser met fictieve GPS-data.
- Controleer import en herimport met 53 restaurants en 70 routes: geen duplicaten, twee afzonderlijke restaurantsoorten, gelijke wandelafstanden met verschillende startpunten, behoud voorkeuren, lege velden wissen niets.
- Controleer GPS toestaan, weigeren, wissen, vernieuwen, routefout en verouderde routeaanvragen. Geen vast vertrekpunt; geen GPS of reistijden in localStorage, CSV of JSON.
- Test PDOK exacte straat, huisnummer, huisletter en postcode, verkeerde matches, ontbrekende postcode, dienstfout en bestaande handmatige coördinaten.
- Test CSV-export/herstel en JSON-export/herstel zonder de echte browserdatabase te overschrijven.
- Test kaart, filters, legenda, statusbewerking, navigatie, menuweergave en mobiele breedte; geen wijziging van eetkeuzes.

## Release-eindcontrole
- Commit en lees de broncode terug; controleer werkelijke GitHub Pages-versie apart.
- Test live PDOK/OSRM en Leaflet op HTTPS, mobiel en desktop; bij ontbrekende toegang expliciet open laten.
- Controleer privéback-up en documentatiesynchronisatie. Noteer testdatum, omgeving, bewijs en openstaande beperkingen in STATUS.md.
