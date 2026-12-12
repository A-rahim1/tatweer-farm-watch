# Farm Watch Al Dhafra: dated farm canopy loss in the Liwa oasis
 
Tatweer Hackathon Edition 2, Track 1 (Environment).
 
**Live map:** https://a-rahim1.github.io/tatweer-farm-watch/ (English and Arabic)
 
## The problem
- **Place:** Date farms across Al Dhafra, including the Liwa oasis (ADAFSA inspected about 2.35 million palms on 7,513 farms in the region).
- **Group:** Agriculture and environment inspectors, who cannot visit every farm, and owners and managers of small and family date farms.
- **Problem:** Farms decline quietly. By the time loss is noticed on the ground, it is often years old, and no one can say when it started.
 
## What this is
A free, public web map that uses open Sentinel-2 satellite images to show where green farm canopy in the Liwa oasis has fallen since winter 2020-21, in which winter it was lost by, and whether the loss was sudden or gradual.
 
- 2,010 farm blocks of 200 m (4 ha each), one green score per winter, 2020 to 2026.
- 23 blocks flagged as collapsed, each dated to a winter and ranked in a downloadable inspection list.
- Find a farm by coordinates or block number, compare it with neighbours within 1 km, and print a one-page report.
 
Liwa farms are mostly date palms, but the satellite sees all green cover, not palms alone. It does **not** measure salinity and cannot tell the cause of a loss.
 
## How well it works
In a blind check of 30 stratified blocks, 8 of 12 collapsed flags showed visible loss in historical imagery, and 8 of 9 visible losses were flagged. The sample is small and not random. A softer "watch" level failed the check (0 of 6) and was removed. Loss dating was checked on 4 blocks, none contradicted. Details and failures: `validation/validation_results.md`.
 
## Field checks and privacy
Field checks are public. The form asks people not to enter names or personal details and not to photograph people. An optional contact field is stored privately (the website's key cannot read it) and is used only to confirm a check is genuine. Photos are resized in the browser and lose their location data. The site uses Supabase's publishable key, which is public by design and limited by database rules; no secret key is in this repo.
- **Field pack:** a printable PDF of the top 5, top 10 or all flagged blocks, in priority order. It has a cover list and one page per block with coordinates, a Maps link, the winter strip, and blank boxes for an inspector to fill in on site and enter afterwards. It needs no signal once printed.

## Status
see [STATUS.md](./STATUS.md)
 
## Repo layout
- `pipeline/` satellite processing and scoring (Python; notebook run in Google Colab)
- `data/` raw pipeline outputs (block statistics and the raw block map)
- `docs/` the website (static, served by GitHub Pages); `docs/data/` holds the data the site reads
- `validation/` how the flags were checked against historical imagery, including failures
- `supabase/` database setup for field checks; contains no secrets
- `partnership/` feedback and letters from Al Dhafra entities (shared with permission)
- `AI_TOOLS.md` AI tools used and for what
- `WHAT_EXISTS.md` existing monitoring work and how this differs
 
## Run the site locally
```
cd docs
python -m http.server 8000
```
Then open http://localhost:8000.
 
## Data and attribution
Contains modified Copernicus Sentinel data (2020-2026), accessed through the Element84 Earth Search open-data catalogue. Basemaps: Esri World Imagery and OpenStreetMap contributors. Libraries: Leaflet and Chart.js. Font: Readex Pro (SIL Open Font License, `docs/vendor/fonts/OFL.txt`).
 