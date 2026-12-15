# Google Drive-synchronisatie (v1.13)

## Eenmalige configuratie
De app is een statische GitHub Pages-site. De ChatGPT Drive-koppeling geeft de website geen Google-inlogrecht. Er is geen server of geheim in de openbare broncode. Gebruik een eigen Google OAuth-webclient-ID. Dit is geen API-sleutel of clientgeheim. De Drive API vraagt normaal geen betaald abonnement; Google-quota blijven van toepassing.

1. Open https://console.cloud.google.com/ en selecteer of maak een project.
2. Activeer Google Drive API: https://console.cloud.google.com/apis/library/drive.googleapis.com .
3. Configureer Google Auth Platform (Branding, Audience, Data Access). Bij External/Testing: voeg je eigen Google-account toe als testgebruiker. Gebruik de beperkte scope `https://www.googleapis.com/auth/drive.file`.
4. Maak onder Clients een OAuth-client van type Web application. Voeg bij Authorized JavaScript origins exact `https://marissawessels7-sys.github.io` toe (geen pad). Geen clientgeheim in de website invoeren. Kopieer de client-ID die eindigt op `.apps.googleusercontent.com`.
5. Open https://marissawessels7-sys.github.io/Uitjes-en-plekjes/ in Chrome. Controleer v1.13. Open Google Drive synchronisatie, plak de ID en tik Google verbinden. Kies je eigen account en verleen toestemming. Er wordt eerst naar een bestaand appbestand gezocht. Als er geen is, wordt een privé `Uitjes_actueel.json` in Mijn Drive aangemaakt, mits er lokale gegevens zijn. Verplaats het bestand desgewenst binnen Drive naar de bestaande privémap Uitjes en plekjes. Het ID blijft gelijk. De app maakt het bestand niet openbaar.
6. Controleer 'Gesynchroniseerd' en de link naar het bestand. Wijzig een onschuldig testveld en controleer de nieuwe versie op Drive. Maak de wijziging ongedaan en controleer opnieuw.

## Gedrag en veiligheid
- Alle wijzigingen worden eerst lokaal opgeslagen. Bij een actieve Google-verbinding volgt een uitgestelde automatische upload; offline of bij verlopen toestemming blijft de lokale versie bewaard. 'Nu synchroniseren' probeert opnieuw. De browser kan geen achtergrondwerk beloven als de app gesloten is.
- Bij opnieuw openen of verlopen toegang: tik Google verbinden of Nu synchroniseren. Bij een bestaand bestand vraagt de app geen verplichte accountkeuze meer (prompt lege string); Google kan zelf nog om aanmelding of bevestiging vragen. Bij geldige toegang wordt het token hergebruikt. Gebruik Ander account kiezen voor een expliciete accountkeuze; het bestaande bestands-ID blijft behouden, bij geen toegang stopt de synchronisatie. Het toegangstoken blijft alleen in het geheugen. Geen clientgeheim, token, actuele GPS of berekende reistijden in het JSON-bestand of op GitHub. Client-ID, bestand-ID en laatste checksum worden lokaal bewaard.
- Drive.file beperkt de toegang tot appbestanden. Het gekozen bestand mag niet gedeeld zijn. Deel het ook later niet. Bestaande andere Drive-bestanden worden niet automatisch overschreven.
- De app leest de cloudversie vóór een upload en vergelijkt de SHA-256 met de laatste gesynchroniseerde versie. Bij afwijking stopt de upload. Het appbestand kan dan bewust worden geladen; de huidige lokale gegevens worden eerst lokaal bewaard en als JSON gedownload. Dit is geen atomair meerapparaten-mergeprotocol: gebruik één bewerkend apparaat tegelijk. Er kan een race bestaan tussen controleren en schrijven; er wordt waar beschikbaar een ETag meegestuurd, maar live servergedrag is nog niet gevalideerd.
- Bij een onbekend of verwijderd bestand, verkeerde accountkeuze of meerdere appbestanden stopt de koppeling; er wordt niet willekeurig een bestand vervangen. Verbindingsstop verwijdert geen gegevens of Drive-bestand. Google-toestemming kan desgewenst in Google-accountinstellingen worden ingetrokken.
- Handmatige JSON-back-ups blijven beschikbaar. De eerdere regionale kandidaatbestanden worden niet automatisch geïmporteerd.

## Verificatie
JavaScript-syntaxis en 11 functionele checks uitgevoerd met gecontroleerde Drive-antwoorden en echte appfuncties. Live v1.12 Pages is bevestigd op telefoon en in Chromium (run 49618854714). De browsertest van gesimuleerde Drive-aanmaak, upload en conflictstop is geslaagd. Eerste live OAuth, bestandsaanmaak en handmatige synchronisatie na verplaatsing zijn op 15 december bevestigd. Automatische upload na echte wijziging, netwerkfouten en aanmeldgemak v1.13 moeten nog op de telefoon worden bevestigd. Geen gegarandeerde stille herverbinding of synchronisatie bij gesloten app.

Bronnen: https://developers.google.com/identity/oauth2/web/guides/use-token-model ; https://developers.google.com/workspace/drive/api/guides/api-specific-auth ; https://developers.google.com/workspace/drive/api/guides/manage-uploads .
