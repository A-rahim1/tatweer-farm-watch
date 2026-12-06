# Farm Watch: early warning for abandoned date farms in Al Dhafra
 
Tatweer Hackathon Edition 2, Track 1 (Environment).
 
## The problem
- **Place:** Date farms across Al Dhafra, including the Liwa oasis (ADAFSA inspected about 2.35 million palms on 7,513 farms in the region).
- **Group:** Owners and managers of small and family date farms.
- **Problem:** Salt and water stress build up quietly. EAD/FAO figures for Abu Dhabi report average soil salinity of 8-16 dS/m, about 50% yield loss for date palm and around 8,000 abandoned farms. A farm owner has no simple way to see early that their farm is slipping.
 
## What this is
A free map that uses public Sentinel-2 satellite imagery to show, for each farm in a study area, how its palm canopy has changed year by year, and to flag farms whose canopy has collapsed or is falling faster than their neighbours.
 
It does **not** measure salinity. It reports canopy change and risk only.
 
## Status
See STATUS.md (kept up to date).
 
## Repo layout
- `pipeline/` satellite processing (Python)
- `data/` outputs the website reads (GeoJSON/JSON)
- `docs/` the website (static, served by GitHub Pages)
- `validation/` how the flags were checked against historical imagery, including failures
- `partnership/` letters, emails or photos from Al Dhafra entities
- `AI_TOOLS.md` AI tools used and for what
 
## Data and attribution
Contains modified Copernicus Sentinel data (2019-2026), accessed through public open-data copies.