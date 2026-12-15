# Uitjes en plekjes v1.12

Deze versie is gebaseerd op het teruggevonden HTML-bestand v1.4 van 3 december 2026. De online GitHub-versie was v1.2 bij de controle op 15 december 2026. De broncode v1.10 is gepubliceerd op de main-branch en opnieuw gecontroleerd. De live GitHub Pages-versie v1.10 is op 15 december 2026 op de telefoon van de eigenaar bevestigd.

## Gebruik en migratie

De app blijft op dezelfde GitHub Pages-URL om de bestaande browsergegevens op die oorsprong te behouden. Open de pagina opnieuw. De bestaande lokale database wordt opgeschoond: oude vertrekpunten en reistijden verdwijnen, bestemmingen, favorieten, routegegevens, menu's en instellingen blijven in de browser. Nieuwe GPS-reistijden staan alleen in het tijdelijke geheugen en worden niet in exports opgenomen. De kaart opent zonder vast thuiscentrum.

Geef locatietoestemming wanneer de browser daarom vraagt; zonder toestemming blijven reistijden onbekend. Via Vertrekpunt kan de GPS-locatie opnieuw opgehaald of gewist worden. De openbare OSRM-routeplanner ontvangt bij een routeberekening de vertrek- en bestemmingscoördinaten; de dienst kan verzoeken loggen. De app gebruikt geen actuele verkeersinformatie.

## CSV en back-ups

- Gebruik Samenvoegen om nieuwe en bestaande regels vanuit een CSV te verwerken. Niet-lege geïmporteerde velden vullen of actualiseren bestaande velden; lege velden wissen niets. Ingevulde persoonlijke beoordelingen en bezoekstatussen blijven standaard behouden, ook wanneer de CSV een niet-leeg veld bevat. Alleen expliciet aanvinken staat overschrijven toe. Dubbele identiteiten worden overgeslagen; restaurantsoorten en verschillende wandelstartpunten blijven afzonderlijk. Bestemmingscoördinaten uit CSV worden bij import toegepast en bij export behouden. Bij meerdere mogelijke matches wordt niet willekeurig één bestaande regel aangepast.
- Alleen nieuwe regels toevoegen laat herkenbare bestaande regels ongemoeid. Categorie vervangen vraagt bevestiging en is bedoeld voor gecontroleerde volledige imports; maak vooraf een back-up.
- Exporteer Restaurantjes.csv en Looproutes.csv vanuit de app. Reistijden en benoemde vertrekpuntvelden worden verwijderd. De app behoudt persoonlijke beoordelingen en bezoektijden in de gebruikersgegevens.
- Download via Back-up downloaden een opgeschoonde JSON-back-up van de eigen appgegevens en bewaar die in een privémap. Het ZIP-bestand met deze release bevat alleen de broncode en documentatie, niet de persoonlijke database.
- GitHub Pages is openbaar. De app leest vooralsnog lokaal geïmporteerde bestanden, niet automatisch publieke CSV's; persoonlijke gegevens blijven daardoor buiten de repository. Vanaf v1.12 is optionele Google Drive-synchronisatie mogelijk na eigen OAuth-configuratie; zie SYNC.md.

## Verificatie en openstaande punten

JavaScript-syntaxis is gecontroleerd. De browserlogica is getest met fictieve bestemmingen, GPS-coördinaten en een gesimuleerd OSRM-antwoord: migratie van oude gegevens, berekende reistijden, CSV-samenvoegen, behoud van voorkeuren, CSV-export, schone JSON-back-up, wissen van GPS en geweigerde locatietoestemming. Geen JavaScript-fouten in deze tests.

Live v1.10, Leaflet, JSON-herstel en PDOK zijn op de telefoon bevestigd. De werkelijke OSRM-reistijden en het openen van navigatie op de telefoon zijn nog niet bevestigd. De actuele privé-CSV's zijn teruggevonden en opgeschoond. Import en herimport met de volledige dataset zijn getest: 53 restaurantvermeldingen, 70 wandelroutes, inclusief twee afzonderlijke restaurantvermeldingen op hetzelfde adres en de 15 wandelroutes met eerder gecorrigeerde coördinaten. De vier gecorrigeerde startpunten zijn behouden, niet opnieuw ter plaatse geverifieerd. Menuonderzoek is gedeeltelijk bijgewerkt; niet bevestigde gerechten blijven herkenbaar als zodanig. De Git-geschiedenis en onderzochte Drive-broncode bevatten geen letterlijk huisadres; onbekende kopieën, caches en niet-geïnspecteerde gegevens kunnen niet worden gegarandeerd opgeschoond.

## Adreszoeken vanaf v1.8

De app controleert straatnaam, huisnummer, huisletter en postcode bij PDOK. Onzekere resultaten blijven zonder kaartpositie. Na importeren of wijzigen worden reistijden opnieuw berekend met de tijdelijke GPS-locatie. De laatste echte browserexport bevestigt 123 records en 71 van 71 opgeslagen kaartposities, inclusief drie gecorrigeerde wandelstartpunten. De aanvullende kaartcontrole van 16 oudere labels ondersteunt zeven adresvarianten en één restaurantlocatie op ongeveer 5 m van de bestaande pin; acht blijven onvoldoende onderbouwd. Een adresvariant is geen onafhankelijk exact coördinaat. De eetkeuzes en menu's zijn bewust niet verder gewijzigd.

Vanaf v1.9 worden ontbrekende of afwijkende postcodes geweigerd en dienstfouten apart geteld. De website en PDOK zijn op de telefoon bevestigd; rechtstreekse externe verzoeken blijven in de uitvoeromgeving geblokkeerd.

## CSV-workflow v1.10
Meerdere CSV's tegelijk selecteren. Alle bestanden worden vooraf geparseerd; bij vervangen maximaal één bestand per categorie. Ingevulde persoonlijke beoordelingen en bezoekstatussen blijven standaard behouden; expliciet aanvinken staat overschrijven toe. De importlogica is getest met de 123 bestaande records, inclusief herimport, vervanging, favorieten, 15 bestaande routecoördinaten en JSON-serialisatie. De live herstelinterface is inmiddels gebruikt.

## Eindcontrole gegevens en routefuncties (15 december 2026)
De daadwerkelijke browserexport na PDOK is privé veiliggesteld. De drie gecorrigeerde wandelstartpunten en de zestien adrescontroles staan in de private eindcontroleset. 123 unieke IDs en identiteiten, 71 groepen, CSV 53/70, 71/71 gesimuleerde reistijden (25+25+21), alle 71 navigatielinks, filters en foutafhandeling zijn getest op de echte v1.10-functies. De GPS-vertrekpositie en reistijden blijven buiten de back-up. De test gebruikt gesimuleerde antwoorden; live OSRM en Maps-opening zijn niet bevestigd. Zie STATUS.md en de privé-eindcontrole.

## v1.11 — kaartbronlabels en controle
Een fout in de opstartlus gaf per ongeluk toestemming voor overschrijven via een array-index. v1.11 behoudt bestaande labels en posities bij opstarten, en labels bij identieke CSV-coördinaten. Handmatige positiecorrecties en gevonden PDOK-posities synchroniseren de coördinaatvelden van alle items op hetzelfde adres. Restaurantkaartjes hebben een knop Adres controleren: alleen een exacte PDOK-match wordt aangeboden, bij een afwijkende positie is expliciete bevestiging vereist, bij geen match of dienstfout blijft de pin staan. De bron wordt getoond. De routeplanner meldt onbereikbare bestemmingen apart. 15 geautomatiseerde regressiechecks op de werkelijke functies met de 123 records zijn geslaagd, inclusief 71 gesimuleerde reistijden en navigatielinks, geen echte live OSRM-test. De nieuwste gebruikersback-up is al veiliggesteld; geen herimport nodig. Een extra privé-back-up met herstelde bronlabels is optioneel en mag niet zonder nieuwe gegevenscontrole worden geïmporteerd.

## v1.12 — Drive en eetlegenda
De eetlegenda onder de kaart bevat aanklikbare filters Lunch, Diner, Lunch én diner en Overige restaurants, met de bestaande kleuren. Tik opnieuw of op Alle eetplekken om te wissen. De optionele Drive-koppeling werkt lokaal-eerst, via beperkte drive.file-toestemming. Zie [SYNC.md](SYNC.md) voor eenmalige OAuth-configuratie, herstel, conflicten en beperkingen. Live verbinding nog niet bevestigd.

## Automatische browsertests
Open de tab Actions, workflow Browsercontroles. De twee jobs testen broncode en publieke Pages-HTML met fictieve gegevens in een schone Chromium-context. Push naar main/test/** of Run workflow. Screenshots zijn korte tijd beschikbaar in de workflow-artifacts en bevatten uitsluitend testdata; kaarttegels zijn placeholders. Zie TESTPLAN.md voor reikwijdte en beperkingen. Geen toegang tot de echte telefoonbrowser, Google-account of privégegevens.
Op main wordt na geslaagde broncodetests ook een tijdelijke openbare broncode-ZIP gemaakt, zonder privédata. Eerste succesvolle testbranch-run: https://github.com/marissawessels7-sys/Uitjes-en-plekjes/actions/runs/49618854714. Bij live-job: vergelijking met checkout is alleen verplicht op main; wacht begrensd op Pages. Een geslaagde test met gesimuleerde diensten bewijst geen werkelijke GPS, OAuth, kaarttegels of autorijtijden.
