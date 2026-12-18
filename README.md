# House of Growth

Statische Nederlandstalige website op de bestaande publieke ChatGPT Site.

## Teksten en routes
- `content/homepage-copy.json`: goedgekeurde homepage- en contactteksten.
- `content/team.json`: gezamenlijk teamverhaal en drie profielen.
- `services.json`: tien diensten in de afgesproken volgorde. Marketingstrategie, consultancy, Meta Ads en contentcreatie zijn bijgewerkt met de tekstfeedback van 18 december.
- `python3 scripts/apply-homepage-copy.py` past de homepagekopij toe.
- `python3 scripts/build-services.py` genereert diensten, Team, Contact, navigatie en versiehashes van assets.

## Feedback 17 december
Rode intro met olijfgroen woordmerk. De groene strook bevat Your co-founder in growth. De aanpaksectie gebruikt bordeaux, beige en olijf. Het founderblok op de homepage is vervangen door diensten en een CTA. De knop Diensten linkt rechtstreeks naar het overzicht; de aparte pijl opent het submenu. Dienstnamen wisselen beige en olijfgroen af. Kennismakingsknoppen zijn groen. Team heeft een gezamenlijk verhaal en ongeveer even lange profielen. Esmée heet Founder & Creative Growth Partner. Contact staat op /contact/.

## Video, nog af te stemmen
De videostreams in showreel-desktop-v2.mp4 en showreel-mobile-v2.mp4 zijn technisch identiek aan de aangeleverde Showreel final_1.mp4 en Showreel 9x16.mp4. Er zijn geen extra shots toegevoegd. De opdrachtgever moet nog aangeven welke shots uit deze aangeleverde montage verwijderd moeten worden, of een nieuwe montage sturen. De video-inspectie via de connector liep vast; de vergelijking van videostreams is lokaal uitgevoerd met SHA-256.

## Publicatie
Behoud project appgprj_6b1aa57162208191844df5c4ecf6e8e5 en de bestaande publieke URL. De preview houdt noindex, nofollow tot de definitieve lancering. De site blijft voorlopig via ChatGPT gehost.

## Pagina’s en boekingen, 18 december
- `content/approach.json`: het stappenplan op `/onze-aanpak/`.
- `content/cases.json`: toekomstige echte klantcases op `/klantcases/`; lege lijst toont een korte aankondiging.
- `content/booking.json`: bevestigde Microsoft Bookings-link van Esmée. Zonder link opent de team-CTA een e-mail; er is dan geen automatische beschikbaarheidscontrole.
- `docs/outlook-booking-setup.md`: stappen voor Outlook, Teams en het koppelen van de boekingslink.

De homepage toont nu dezelfde dienstwoorden als de dienstenpagina op donker bordeaux. De aanpaksectie is ook donker bordeaux. Growth en de teamintroductiekop zijn cursief. De correcte teamnaam is Semita de Lang.

## Standalone gebruik en GitHub
Deze complete bronkopie bevat HTML, CSS, JavaScript, content, lettertypen, beelden en video’s. Start lokaal met `python3 -m http.server 8766 --directory dist`. Publiceer de map `dist/` als website-root op een statische host. De GitHub-repository is privé: https://github.com/aymeejanssen/house-of-growth. De wijzigingen zijn op 18 december 2026 gepubliceerd als Sites-versie 41. Noindex blijft actief tot de definitieve lancering.
