# Uitjes en plekjes v1.10

Deze versie is gebaseerd op het teruggevonden HTML-bestand v1.4 van 3 december 2026. De online GitHub-versie was v1.2 bij de controle op 15 december 2026. De broncode v1.10 is gepubliceerd op de main-branch en opnieuw gecontroleerd. De live GitHub Pages-versie v1.10 is op 15 december 2026 op de telefoon van de eigenaar bevestigd.

## Gebruik en migratie

De app blijft op dezelfde GitHub Pages-URL om de bestaande browsergegevens op die oorsprong te behouden. Open de pagina opnieuw. De bestaande lokale database wordt opgeschoond: oude vertrekpunten en reistijden verdwijnen, bestemmingen, favorieten, routegegevens, menu's en instellingen blijven in de browser. Nieuwe GPS-reistijden staan alleen in het tijdelijke geheugen en worden niet in exports opgenomen. De kaart opent zonder vast thuiscentrum.

Geef locatietoestemming wanneer de browser daarom vraagt; zonder toestemming blijven reistijden onbekend. Via Vertrekpunt kan de GPS-locatie opnieuw opgehaald of gewist worden. De openbare OSRM-routeplanner ontvangt bij een routeberekening de vertrek- en bestemmingscoördinaten; de dienst kan verzoeken loggen. De app gebruikt geen actuele verkeersinformatie.

## CSV en back-ups

- Gebruik Samenvoegen om nieuwe en bestaande regels vanuit een CSV te verwerken. Niet-lege geïmporteerde velden vullen of actualiseren bestaande velden; lege velden wissen niets. Ingevulde persoonlijke beoordelingen en bezoekstatussen blijven standaard behouden, ook wanneer de CSV een niet-leeg veld bevat. Alleen expliciet aanvinken staat overschrijven toe. Dubbele identiteiten worden overgeslagen; restaurantsoorten en verschillende wandelstartpunten blijven afzonderlijk. Bestemmingscoördinaten uit CSV worden bij import toegepast en bij export behouden. Bij meerdere mogelijke matches wordt niet willekeurig één bestaande regel aangepast.
- Alleen nieuwe regels toevoegen laat herkenbare bestaande regels ongemoeid. Categorie vervangen vraagt bevestiging en is bedoeld voor gecontroleerde volledige imports; maak vooraf een back-up.
- Exporteer Restaurantjes.csv en Looproutes.csv vanuit de app. Reistijden en benoemde vertrekpuntvelden worden verwijderd. De app behoudt persoonlijke beoordelingen en bezoektijden in de gebruikersgegevens.
- Download via Back-up downloaden een opgeschoonde JSON-back-up van de eigen appgegevens en bewaar die in een privémap. Het ZIP-bestand met deze release bevat alleen de broncode en documentatie, niet de persoonlijke database.
- GitHub Pages is openbaar. De app leest vooralsnog lokaal geïmporteerde bestanden, niet automatisch publieke CSV's; persoonlijke gegevens blijven daardoor buiten de repository. Er is geen automatische Google Drive-synchronisatie.

## Verificatie en openstaande punten

JavaScript-syntaxis is gecontroleerd. De browserlogica is getest met fictieve bestemmingen, GPS-coördinaten en een gesimuleerd OSRM-antwoord: migratie van oude gegevens, berekende reistijden, CSV-samenvoegen, behoud van voorkeuren, CSV-export, schone JSON-back-up, wissen van GPS en geweigerde locatietoestemming. Geen JavaScript-fouten in deze tests.

Live v1.10, Leaflet, JSON-herstel en PDOK zijn op de telefoon bevestigd. De werkelijke OSRM-reistijden en het openen van navigatie op de telefoon zijn nog niet bevestigd. De actuele privé-CSV's zijn teruggevonden en opgeschoond. Import en herimport met de volledige dataset zijn getest: 53 restaurantvermeldingen, 70 wandelroutes, inclusief twee afzonderlijke restaurantvermeldingen op hetzelfde adres en de 15 wandelroutes met eerder gecorrigeerde coördinaten. De vier gecorrigeerde startpunten zijn behouden, niet opnieuw ter plaatse geverifieerd. Menuonderzoek is gedeeltelijk bijgewerkt; niet bevestigde gerechten blijven herkenbaar als zodanig. De Git-geschiedenis en onderzochte Drive-broncode bevatten geen letterlijk huisadres; onbekende kopieën, caches en niet-geïnspecteerde gegevens kunnen niet worden gegarandeerd opgeschoond.

## Adreszoeken vanaf v1.8

De app controleert straatnaam, huisnummer, huisletter en postcode bij PDOK. Onzekere resultaten blijven zonder kaartpositie. Na importeren of wijzigen worden reistijden opnieuw berekend met de tijdelijke GPS-locatie. De nieuwste browserexport bevat 123 records en 68 van 70 kaartposities; een privé-herstelbestand met drie gecorrigeerde wandelstartpunten heeft 123 records en 71 van 71 opgeslagen posities. Het is nog niet op de telefoon geïmporteerd. De oudere kaartlabels zijn nagekeken; tien exacte pins blijven onbevestigd. De eetkeuzes en menu's zijn bewust niet verder gewijzigd.

Vanaf v1.9 worden ontbrekende of afwijkende postcodes geweigerd en dienstfouten apart geteld. De website en PDOK zijn op de telefoon bevestigd; rechtstreekse externe verzoeken blijven in de uitvoeromgeving geblokkeerd.

## CSV-workflow v1.10
Meerdere CSV's tegelijk selecteren. Alle bestanden worden vooraf geparseerd; bij vervangen maximaal één bestand per categorie. Ingevulde persoonlijke beoordelingen en bezoekstatussen blijven standaard behouden; expliciet aanvinken staat overschrijven toe. De importlogica is getest met de 123 bestaande records, inclusief herimport, vervanging, favorieten, 15 bestaande routecoördinaten en JSON-serialisatie. De live herstelinterface is inmiddels gebruikt.

## Eindcontrole gegevens en routefuncties (15 december 2026)
De daadwerkelijke browserexport na PDOK is privé veiliggesteld. De drie gecorrigeerde wandelstartpunten en de zestien adrescontroles staan in de private eindcontroleset. 123 unieke IDs en identiteiten, 71 groepen, CSV 53/70, 71/71 gesimuleerde reistijden (25+25+21), alle 71 navigatielinks, filters en foutafhandeling zijn getest op de echte v1.10-functies. De GPS-vertrekpositie en reistijden blijven buiten de back-up. De test gebruikt gesimuleerde antwoorden; live OSRM en Maps-opening zijn niet bevestigd. Zie STATUS.md en de privé-eindcontrole.
