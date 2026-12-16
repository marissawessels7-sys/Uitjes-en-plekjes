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

## Aanvullende regressies v1.10
- Controleer bij CSV-batchimport voorafgaande validatie van alle bestanden, maximaal één bestand per categorie bij vervangen en standaardbescherming van ingevulde persoonlijke velden.
- Controleer bij routeverzoeken de batchgrens (25), null-duur, HTTP-fout, tijdelijke GPS en juiste bestemmingsparameter voor alle groepen. Wandelroutes navigeren op coördinaten, restaurants op adres. Geen vaste origin-parameter.
- Geslaagd 15 december 2026: 123 unieke records, 71 groepen, 53/70 CSV, JSON-cleanDB, gesimuleerde routes (25+25+21), 71 gegenereerde navigatielinks en filters. Echte GPS/reistijden en het openen van Maps op de telefoon afzonderlijk controleren.

## Aanvullende regressies v1.11
- Voer test_regression.cjs uit met index.html en optioneel een privé-JSON-back-up. 15 checks geslaagd op 15 december 2026 met de 123 records. Test actual source functions, niet live diensten.
- Controleer behoud bronlabels bij opstarten, gelijke coördinaten, numerieke index; synchronisatie raw-coördinaten bij positiecorrectie. Test geen match, bevestiging weigeren, accepteren en dienstfout.
- Controleer routebatches, null-duurmelding, HTTP-fout, filters, navigatielinks en afwezigheid van vertrek-GPS/reistijdcache in opslag. Test daadwerkelijke app afzonderlijk op mobiel.

## v1.12
Test eetlegenda (vier categorieën, reset, combinatie met filters), lokale opslag vóór upload, Drive-bestand aanmaken, bijwerken, onveranderd overslaan, afwijkende cloudversie, gedeeld bestand, tokenverloop, privacyfiltering en herstelkopie. Test live OAuth/Drive en op Android na configuratie; gesimuleerde diensten bewijzen geen live koppeling.

## Automatische browsertests (15 december 2026)
Workflow `.github/workflows/browser-tests.yml`, script `tests/browser_test.py`. Broncode en live HTML in aparte jobs op standaard Ubuntu-runners. Elke push naar main/test/** en handmatig via Actions. Chromium, mobiel 390×844 en desktop 1280×900. Verse context zonder bestaande browsergegevens; uitsluitend synthetische CSV/JSON, fictieve GPS, gesimuleerde OSRM/Drive; echte Leaflet 1.9.4 uit lokaal testpakket, transparante kaarttegels, overige externe verzoeken geblokkeerd. Controle: kaartpinnen, alle eetlegendacategorieën/reset, afstandslegenda, menuweergave, import/herimport, persoonlijke bescherming, instellingen, export/herstel, GPS-batches/null/filters/navigatielink en Drive-create/update/conflict. Live job laadt echte openbare HTML, op main vergelijkt hij deze met checkout. Screenshots alleen van fictieve gegevens, drie dagen bewaard. Geen bewijs van echte GPS, OAuth, route-uitkomst, OSM-tegels of eigen telefoongegevens. Run 49618854714 geslaagd (15 december 2026): 4 broncodetests en 1 live test, bytegelijke live HTML, screenshots daadwerkelijk opgehaald en visueel bekeken. Eerste run 49618705176 faalde vóór de tests door de workflowconfiguratie; gecorrigeerd. Op main volgt na de broncode-job een schone broncode-ZIP van HEAD als tijdelijke artifact. Controleer run en ZIP; privé archiveren. Eerste main-run afzonderlijk controleren. Bij fout: logs lezen, geen stabiele publicatie claimen, appcode niet onnodig wijzigen.

## v1.13
Test gesimuleerde Google-aanmelding: eerste koppeling select_account, geldige token hergebruiken zonder OAuth-aanvraag, na herladen geen automatische popup, Nu synchroniseren met bestaande koppeling gebruikt lege prompt, verlopen token idem, Ander account kiezen gebruikt select_account; geen overbodige PATCH en geen token in opslag. Behoud bestaande conflict- en privacyregressies. Live Google-interactie alleen op eigen apparaat te bevestigen.

## Aanvullende synchronisatietest (16 december 2026)
Browsertest test_simulated_settings_sync_roundtrip: wijzig markergrootte 26 naar 44 via echte UI, automatische PATCH zonder handmatige sync, behoud alle overige velden, externe wijziging terug naar 26, conflictstop, annuleren, bewust cloudherstel met gedownloade en lokale herstelkopie, geen onbedoelde PATCH, herstel blijft na herladen behouden. Alleen synthetische gegevens en gesimuleerde Google-diensten. Geen toegang tot echte telefoon of OAuth; echte apparaattest afzonderlijk. Run 49673770840: zes broncodetests en één live test geslaagd.
