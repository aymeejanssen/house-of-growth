# Online koffie met Esmée via Microsoft Bookings

De website is voorbereid in `content/booking.json`. Er staat nog geen boekingslink in, omdat Esmée die vanuit haar eigen Microsoft 365-agenda moet aanmaken. Tot die tijd opent de teamknop een e-mail aan Esmée en wordt er geen live beschikbaarheid beloofd.

1. Open https://book.ms en meld aan als `esmee@houseofgrowth.amsterdam`.
2. Open **Persoonlijke boekingspagina** en maak een afspraaktype **Online koffie met Esmée**.
3. Kies een duur, bijvoorbeeld 30 minuten, en een online afspraak via Microsoft Teams.
4. Stel beschikbare uren, eventuele buffertijd en de minimale tijd vóór een boeking in. Zorg dat bestaande afspraken die niet geboekt mogen worden in Outlook als **Bezet** staan.
5. Sla het afspraaktype op en kopieer de deelbare boekingslink. Gebruik geen eenmalige link voor de websiteknop.
6. Zet die URL in `content/booking.json` bij `url`, voer `python3 scripts/build-services.py` uit en publiceer de website.
7. Controleer de link als bezoeker: een vrij tijdstip is boekbaar, een bezet tijdstip ontbreekt, en de bevestiging bevat de Teams-link. Een testboeking kan pas na afstemming met Esmée worden gemaakt.

De organisator heeft een geschikte Bookings-licentie nodig. Beschikbaarheid en functies zijn ook afhankelijk van de Microsoft 365-instellingen van de organisatie.

Microsoft-documentatie:
- https://learn.microsoft.com/en-us/microsoft-365/bookings/personal-bookings-faq?view=o365-worldwide
- https://learn.microsoft.com/en-us/microsoft-365/bookings/create-new-meeting-type?view=o365-worldwide

# Klantcases aanvullen

Voeg de echte cases toe aan `content/cases.json`, onder `cases`. Iedere case bevat `client`, `title`, `description`, `image` (bestandsnaam in `dist/assets/`) en `alt`. De lege lijst toont nu alleen een korte aankondiging, geen verzonnen klanten of resultaten. Voer na het aanvullen de generator opnieuw uit.
