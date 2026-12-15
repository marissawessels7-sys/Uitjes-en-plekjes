# Ontwikkelafspraken voor Uitjes en plekjes

## Werkwijze
- Ontwikkel de webapp in ChatGPT, voorlopig niet in Codex of Android Studio.
- Gebruik de bestaande GitHub-repository en GitHub Pages; behoud de URL en lokale gegevens.
- Werk zelfstandig per fase. Vraag alleen om hulp bij noodzakelijke rechten, onomkeerbare keuzes of tests die uitsluitend op het toestel van de gebruiker kunnen worden uitgevoerd.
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
- Bij samenvoegen: werk herkenbare bestaande regels bij; behoud bestaande niet-lege gegevens wanneer de import een leeg veld heeft; behoud favorieten; vermijd dubbele regels. Gebruik expliciet vervangen voor een volledige, gecontroleerde categorie-import. Bewaar een back-up vóór een vervangende import.
- Controleer bij menuonderzoek de werkelijke menukaart, bron en controledatum; categoriseer lunch/diner op passende bevestigde gerechten.
- Verander alleen routecoördinaten wanneer een startpunt is geverifieerd.
