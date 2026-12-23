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

## Definitieve video’s
De op 18 december opnieuw aangeleverde `Showreel final.mp4` (desktop) en `Showreel 9x16.mp4` (mobiel) zijn ongewijzigd opgenomen als `showreel-desktop-v3.mp4` en `showreel-mobile-v3.mp4`. Beide duren 8,72 seconden. Homepage en Contentcreatie gebruiken deze versies.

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

## GitHub Pages
The public website is deployed from `main` by `.github/workflows/pages.yml`. Each push regenerates the website, validates internal links and uploads only the static website output. The Pages project path is `/house-of-growth/`.

Public URL: https://aymeejanssen.github.io/house-of-growth/

Local Pages build: `python3 scripts/build-services.py` followed by `python3 scripts/prepare-pages.py --base-path /house-of-growth`. The `_site/` output is ignored by Git. Original `dist/` stays usable at a domain root, including the previous ChatGPT preview. Changes to GitHub do not update that old ChatGPT URL.

De homepage gebruikt de opnieuw aangeleverde `Showreel final_6.mp4` (desktop) en `Showreel 9x16_5.mp4` (mobiel), ongewijzigd opgeslagen als `showreel-desktop-v4.mp4` en `showreel-mobile-v4.mp4`. Beide duren 8,64 seconden. De bijbehorende posters zijn uit deze video’s gehaald.
