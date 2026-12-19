# Ontwikkelafspraken voor Uitjes en plekjes

## Werkwijze
- Ontwikkel voorlopig in ChatGPT; houd GitHub en deze documentatie zelfstandig bruikbaar voor Codex (ook met een eigen API-sleutel, zonder ChatGPT-abonnement) en andere ontwikkeltools. Stap alleen op verzoek van de eigenaar over. De app en Drive-sync mogen niet afhankelijk zijn van een AI-dienst; ontwikkel-API-sleutels blijven buiten broncode, repository en appdata. Geen nieuwe betaalde diensten zonder toestemming.
- Gebruik de bestaande GitHub-repository en GitHub Pages; behoud de URL en lokale gegevens.
- Werk alle uitvoerbare fasen zelfstandig achter elkaar af. Stop niet na een inventarisatie of losse commit. Bij een blokkade: documenteer die en voer alle onafhankelijke taken uit. Vraag alleen hulp bij noodzakelijke rechten, onomkeerbare keuzes of apparaatspecifieke tests.
- Behoud de bestaande functies, kaart, filters, gerechten per gang, menucontrole, bezoekstatussen en instellingen. Controleer regressies.
- Maak na iedere afgeronde, geteste fase een duidelijke Git-commit. Publiceer alleen wanneer de benodigde GitHub-schrijfrechten beschikbaar zijn.
- Werk bij elke stabiele versie de changelog bij. Maak een schone broncodeback-up en documenteer herstel. Bewaar persoonlijke gegevens apart van de openbare broncode.

## Privacy
- Geen vast huisadres, thuiscoördinaten of handmatige vertrekpunten in de code, GitHub, CSV of back-ups.
- Vraag bij het openen en op verzoek de actuele GPS-locatie op. Bewaar deze en de daaruit berekende autorijtijden alleen in het tijdelijke geheugen.
- Verwijder verouderde vertrekpuntvelden en reistijdkolommen bij laden, importeren, herstellen en exporteren. Behoud adressen en coördinaten van bestemmingen.
- Stuur GPS-coördinaten alleen voor de noodzakelijke routeberekeningen naar de routeplanner; licht de gebruiker daarover in. Geef geen verzonnen reistijden wanneer GPS of de routeplanner niet werkt.
- Zet persoonlijke bezoekstatussen, beoordelingen en volledige gebruikersback-ups niet zonder expliciete toestemming in de openbare repository. Bewaar de CSV-gegevens bij voorkeur in privéopslag en importeer ze in de app.
- Wis geen oude bronbestanden die de enige beschikbare volledige versie kunnen zijn. Verwijder verifieerbaar besmette kopieën na veilige opschoning en controle; een verwijderde openbare Git-commit kan nog extern gekopieerd zijn.

## Gegevens
- De gebruiker en ChatGPT vullen CSV-bestanden aan. De app hoeft niet zelf restaurants, wandelroutes of menukaarten te onderzoeken.
- Gebruik Restaurantjes.csv en Looproutes.csv. Bewaar bestaande velden, menucontrole, persoonlijke statussen en routecoördinaten. Lege velden zijn onbekend, geen verzonnen informatie.
- Bij samenvoegen: werk herkenbare bestaande regels bij; behoud bestaande niet-lege gegevens wanneer de import een leeg veld heeft; behoud favorieten; vermijd dubbele regels. Ingevulde persoonlijke beoordelingen en bezoekstatussen zijn standaard beschermd tegen overschrijven, ook door niet-lege importvelden; overschrijven is uitsluitend opt-in. Gebruik expliciet vervangen voor een volledige, gecontroleerde categorie-import. Bewaar een back-up vóór een vervangende import.
- Controleer bij menuonderzoek de werkelijke menukaart, bron en controledatum; categoriseer lunch/diner op passende bevestigde gerechten.
- Verander alleen routecoördinaten wanneer een startpunt is geverifieerd.

## Overdracht
- Lees bij elke nieuwe sessie AGENTS.md, README.md, STATUS.md, CHANGELOG.md, HERSTEL.md en TESTPLAN.md. Controleer de actuele main-branch voordat je schrijft.
- Houd STATUS.md en CHANGELOG.md bij iedere afgeronde fase actueel. Synchroniseer de documentatie naar de private Drive-projectmap als de koppeling dat ondersteunt; meld mislukte synchronisatie.
- Menuonderzoek en nieuwe eetkeuzes zijn uitgesteld totdat de eigenaar deze expliciet hervat. Werk technische taken ondertussen zelfstandig af.
- Rapporteer alleen uitgevoerde wijzigingen en werkelijk uitgevoerde tests als gereed. Een GitHub-commit is geen bewijs van een geslaagde live deployment.

- Controleer bij wandelstartpunten de routekleur én afstand en gebruik een gepubliceerde parkeerplaats/startpuntcoördinaat in plaats van een willekeurig huisadres. Houd onzekere oude kaartlabels herkenbaar; geen coördinaten gokken. Een ondersteunde adresvariant is niet automatisch bewijs voor een exacte kaartpin.

## Kaartbronlabels vanaf v1.11
Bewaar bestaande kaartlabels bij opstarten en bij identieke CSV-coördinaten. Alleen expliciet overschrijven mag een afwijkend punt vervangen. Synchroniseer raw-coördinaatvelden bij handmatige of PDOK-positiecorrecties. Controleer bestaande restaurantpins alleen op expliciet verzoek via de exacte PDOK-match, bevestig afwijkende resultaten, en laat bestaande pins bij dienstfouten of geen match staan. Publiceer nooit persoonlijke dataset of bronlabelback-up. Verwar opgeslagen posities, ondersteunde adresvarianten en onafhankelijk geverifieerde coördinaten niet.

## v1.12
Behoud lokale opslag en optionele beperkte Drive OAuth-toestemming. Nooit tokens/geheimen of privégegevens publiceren. Geen cloudoverschrijving bij waargenomen verschil; één bewerkend apparaat tegelijk. Houd SYNC.md actueel. Claim geen live koppeling zonder bewijs.

## Automatische browserregressies
Gebruik de bestaande workflow Browsercontroles en tests/browser_test.py voor wijzigingen. Test eerst op een aparte test/**-branch, lees beide jobresultaten en logs, controleer screenshots indien beschikbaar, publiceer pas stabiele wijzigingen op main. Main controleert live HTML tegen checkout en maakt een broncode-ZIP na geslaagde broncodetest. Alleen synthetische gegevens, fictieve GPS en gesimuleerde externe diensten; geen echte gebruikersdatabase, tokens of privégegevens in openbare testlogs/artifacts. Standaard GitHub-hosted runners, geen betaalde runners, geen Codex/Work vereist. Controleer live OAuth, route-uitkomst en eigen telefoongedrag afzonderlijk. Houd TESTPLAN.md en STATUS.md bij; claim geen afgeronde CI-run voordat status en conclusies zijn teruggelezen.
