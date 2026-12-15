# Changelog

## v1.13 – 15 december 2026
- Hergebruik geldige Drive-toegang; bij herverbinden met bestaand bestand geen geforceerde accountkeuze. Nu synchroniseren kan ook opnieuw verbinden. Expliciete accountkeuze blijft mogelijk.
- Geen permanente tokens, ruimere scopes, gegevenswijzigingen of andere URL. Google kan nog interactie vereisen. Eerste live OAuth en handmatige synchronisatie v1.12 na bestandsverplaatsing bevestigd; v1.13 live aanmeldgemak nog te testen.


## v1.12 – 15 december 2026
- Aanklikbare eetlegenda met vier categorieën en reset.
- Optionele automatische Drive-upload na lokaal opslaan, beperkte drive.file-scope, conflictstop, token uitsluitend in geheugen. Vereist een eigen OAuth-webclient-ID. 11 technische checks geslaagd; live v1.12 bevestigd op telefoon en via CI; live OAuth nog niet bevestigd. Zie SYNC.md.

## v1.11 – 15 december 2026

- Fix opstartlus: een array-index mag geen toestemming zijn om kaartcoördinaten en bronlabels te overschrijven. Identieke CSV-coördinaten behouden het bestaande label.
- Synchroniseer coördinaatvelden van alle records op een adres na een handmatige of PDOK-positiecorrectie. Toon kaartbron en bied afzonderlijke exacte PDOK-controle bij restaurants aan, zonder afwijkende pin automatisch te vervangen.
- Meld onbereikbare bestemmingen in routeplannerstatus. 15 regressiechecks geslaagd op echte functies met gesimuleerde diensten en de 123 records. Live Pages v1.11 en werkelijke OSRM/navigatie nog niet bevestigd.
- Private bronlabelback-up gereconstrueerd zonder wijziging van coördinaten, records of instellingen. Aanvullende kaartcontrole: 7 adresvarianten ondersteund, 1 nabij gelegen onafhankelijk restaurantpunt, 8 onvoldoende onderbouwd.

## v1.10 – 15 december 2026

- Latere eindcontrole zonder broncodewijziging: live JSON-herstel en zes exacte PDOK-matches bevestigd; privé-herstelset met drie gecorrigeerde wandelstartpunten opgebouwd (123 items, 71 groepen met posities). 16 oudere adreslabels beoordeeld; 10 exacte pins blijven onzeker. Gesimuleerde routefuncties, filters en alle navigatielinks geslaagd; werkelijke routeplanner en Maps-opening op telefoon nog niet bevestigd.

- Meerdere CSV-bestanden tegelijkertijd importeren, met voorafgaande validatie.
- Persoonlijke beoordelingen en bezoekstatussen standaard beschermen; overschrijven is opt-in.
- Bij vervangen maximaal één bestand per categorie.
- Volledige importlogica getest met 53 restaurants en 70 wandelroutes: herimport zonder duplicaten, categorie vervangen, behoud favorieten en 15 routecoördinaten, JSON-serialisatie en teruglezen.
- Live browserinterface nog niet geverifieerd.

## v1.9 – 15 december 2026

- Exacte postcode vereist bij automatische adresherkenning.
- Dienstfouten en ontbrekende exacte adresmatches apart weergegeven.
- JavaScript-syntaxis en drie gesimuleerde adresvergelijkingen gecontroleerd.
- Live website en PDOK niet bereikbaar vanuit de webcontrole; geen coördinaten geschat.

## v1.8 – 15 december 2026

- PDOK-adreszoekfunctie controleert straat, huisnummer, huisletter en postcode voordat een positie wordt overgenomen.
- Ongeldige kaartposities worden opnieuw aangeboden voor adreszoeken.
- Vijf gesimuleerde adresvergelijkingstests en JavaScript-syntaxiscontrole geslaagd.
- Werkelijke coördinaten en live mobiele werking nog niet bevestigd.

## v1.7 – 15 december 2026

- Reistijden automatisch vernieuwen na CSV-import, adreszoeken en handmatig wijzigen van bestemmingen.
- Geen nieuwe GPS-aanvraag nodig bij wijzigingen in bestemmingen.
- Verouderde lopende routeberekeningen worden genegeerd.
- Syntaxis en vernieuwingslogica getest.

## v1.6 – 15 december 2026

- Restaurantsoort toegevoegd om afzonderlijke vermeldingen op hetzelfde adres te behouden.
- Voorkom samenvoeging van wandelroutes met gelijke lengte en kleur maar verschillende startpunten.
- Bestemmingscoördinaten bij CSV-import actualiseren en bij export behouden.
- Restaurantbezoekstatus direct in de lijst aanpasbaar.
- Volledige import- en herimporttest met 53 restaurantvermeldingen en 70 wandelroutes geslaagd; 15 eerder gecorrigeerde routecoördinaten behouden.
- GPS- en privacyregressietests geslaagd met gesimuleerde diensten. Live mobiele verificatie blijft open.
- Privé-CSV's apart opgeschoond; geen persoonsgegevens in deze release.

## v1.5 – 15 december 2026 (broncode gepubliceerd)

- Nieuwere v1.4-broncode behouden als basis, inclusief menugroepering en reistijd naast plaatsnaam.
- Handmatig vertrekadres en handmatige vertrekcoördinaten verwijderd.
- Actuele GPS bij openen/vernieuwen, met locatie wissen en onbekende reistijden bij geweigerde toegang.
- Reistijden en GPS uitsluitend tijdelijk in geheugen; legacy-opslag wordt opgeschoond.
- Geen vaste thuisregio als kaartcentrum; kaart opent op Nederland of beschikbare punten.
- CSV-import en -export verwijderen oude reistijd- en vertrekpuntvelden.
- CSV-samenvoegmodus actualiseert herkenbare bestaande regels zonder favorieten of lege importvelden te overschrijven.
- JSON-back-up bevat bestemmingen, gegevens en instellingen, geen GPS-vertrekpunt of routecache.
- Exportnamen Restaurantjes.csv en Looproutes.csv.
- Browsertests met fictieve gegevens geslaagd; broncode gepubliceerd en via GitHub-leescontrole geverifieerd; live browsertest nog open.

## Ontwikkelgereedschap (15 december 2026, appversie ongewijzigd)
- Playwright/Chromium-regressietests en afzonderlijke publieke Pages-controle ingericht. Run 49618854714 op testbranch: 4 broncodetests en 1 live test geslaagd; live HTML gelijk aan checkout. Alleen synthetische data en gecontroleerde externe antwoorden. Geen wijziging in index.html of gebruikersdata. Main-job maakt na geslaagde broncodetest een schone openbare broncode-ZIP. Zie TESTPLAN.md.
