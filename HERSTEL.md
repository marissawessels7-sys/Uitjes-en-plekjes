# Herstel en back-up

1. Haal de laatste gecontroleerde broncode uit de bestaande GitHub-repository, main-branch. Gebruik git clone https://github.com/marissawessels7-sys/Uitjes-en-plekjes.git of download de repository als ZIP. Controleer versie en changelog.
2. Bewaar persoonlijke CSV-bestanden en JSON-back-ups uitsluitend privé op Drive. GitHub is openbaar. De app laadt niet willekeurig bestanden vanuit Drive. Vanaf v1.12 kan één apart appbestand na OAuth-toestemming worden gesynchroniseerd; zie SYNC.md.
3. Open de bestaande HTTPS-webapp; behoud dezelfde URL voor lokale browseropslag. Wis browsergegevens niet voordat een gecontroleerde export is gemaakt.
4. Herstel bij voorkeur via Back-up herstellen (JSON) in een lege/testbrowser, of importeer Restaurantjes.csv en Looproutes.csv via Samenvoegen. Controleer aantallen, favorieten, beoordelingen, menugegevens, routekleuren en posities.
5. Geef desgewenst GPS-toestemming. GPS en reistijden worden niet in exports opgeslagen. OSRM ontvangt coördinaten voor routeberekening; PDOK ontvangt bestemmingsadressen.
6. Bij een foutieve release: herstel de betreffende bronbestanden met een nieuwe commit (git revert waar passend), geen destructieve geschiedeniswijziging. Controleer live deployment. Een oude versie kan privacyproblemen terugbrengen: controleer voor publicatie.
7. Maak na een stabiele fase een ZIP van broncode/documentatie en een afzonderlijke privéback-up met actuele CSV's en indien beschikbaar JSON. Controleer bestanden, aantallen en versie vóór het verwijderen van oude kopieën.

Drive-locatie en privébestandslinks staan in de private documentatieset, niet in de openbare repository. De app is nog geen Android-app; APK is niet van toepassing.

## Meest recente gecontroleerde gegevensset
Gebruik de privé-eindcontroleset (15 december 2026) in Drive, met JSON-herstelbestand, beide CSV's, kaartcontrole en testverslag. Maak vooraf een verse export als de browser sinds de laatste back-up is gewijzigd. JSON-herstel vervangt de lokale database; importeer de CSV's daarna niet opnieuw. Verwacht 123 items, 71 plekken, 71 opgeslagen kaartposities. De live installatie van deze gegevensset is bevestigd via de nieuwste daadwerkelijke browserexport. Er zijn acht onvoldoende onderbouwde oudere restaurantpins; zeven adresvarianten en één nabij gelegen restaurantpunt zijn ondersteund, geen garantie van exactheid. Echte reistijden/navigatie moeten nog worden bevestigd.

## v1.11
Vernieuw de bestaande webapp op dezelfde URL; geen nieuwe import nodig. De codewijziging bewaart lokale gegevens. Een aparte privéback-up met 67 teruggehaalde oude bronlabels en 3 bronlabels voor de gecorrigeerde wandelstartpunten is opgeslagen naast de onveranderde daadwerkelijke browserexport. Deze optionele back-up verandert alleen geo-labels; importeer uitsluitend als er sinds de export geen wijzigingen zijn, of pas de labels veilig samen in een actuele kopie. Gebruik Adres controleren bij een restaurant om een exacte PDOK-match te vergelijken. Bij geen match of fout blijft de bestaande pin behouden.

## v1.12
Het appbestand Uitjes_actueel.json is een aanvullende synchronisatiekopie, geen vervanging van eerdere back-ups. Bij een conflict stopt upload; cloudherstel alleen na expliciete bevestiging en lokale herstelkopie. Zie SYNC.md.
