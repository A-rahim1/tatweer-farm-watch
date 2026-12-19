# What exists, and where Farm Watch fits

Checked 12 Dec 2026 from public sources (links below). This is what I could find in my research, not a full market survey. If a tool exists that I could not find, the claims here are about what I found, and I will correct them.

## One-line position
Farm Watch does not replace farm-management or inspection systems. It is a free regional screening layer: it shows **where** farm canopy has fallen across the Liwa oasis, **by which winter**, and **which blocks to inspect first**, using open Sentinel-2 images and without any farm having to register.

## What I found

| Kind | Example | What it does | Unit and needs | How Farm Watch differs |
|---|---|---|---|---|
| Government satellite count | Mohammed bin Rashid Space Centre with Al Ain Municipality (2021) [1] | AI on satellite images counted and checked the health of about 45,000 palms in Al Ain; reported 98.7% accuracy in under seven days | Individual palms, one city, run by the authority | Not public, not Al Dhafra, a single count rather than a dated history |
| Academic mapping | UAE University, palm age mapping in Abu Dhabi (2021) [2] | Maps young, medium and mature palm plantations (Landsat-8 and WorldView-2) | One map of the emirate; no change over time on the page I read | Farm Watch tracks change winter by winter and dates the loss |
| Academic analysis | UAE University, Al Ain oases biomass and water use (2025) [3] | Oasis-level totals from a 250 m product, 2009 to 2023 | Whole oases | Too coarse for single farms; Farm Watch works at 200 m blocks |
| Farmer-facing satellite platform | EOS Crop Monitoring [4] | Satellite crop health, growth stage, risk alerts, reports | The user's own fields, which they upload or draw | Needs the owner to register fields; Farm Watch screens the whole area |
| Farmer-facing satellite platform | MapMyCrop, based in India [5] | Crop mapping and harvest prediction from satellite images, freemium | Farms and fields; the page I read does not mention the UAE | Not built for Al Dhafra date farms |
| National platform | UAE Space Agency Geospatial Data platform and ICBA's Nabat (2023) [6] | AI on satellite images gives farm owners soil-quality reports; crop disease alerts | Farm owners; the pilot focused on Abu Dhabi | Soil and disease for owners; not a dated map of canopy loss for inspectors |
| Pest sensing | Palmear, Abu Dhabi [7]; AK-Sens, KAUST (pilots in Saudi Arabia) [8] | Detect red palm weevil with sound or fibre-optic sensing, before damage is visible | Trees or farms with installed hardware | Different problem (pests) and different scale (installed sensors); Farm Watch only sees the canopy result from space |
| Authority programmes | ADAFSA (December 2024 page) [9]; Smart Metre project with the Department of Energy (December 2025) [10] | Drones for inspection, self-monitoring and smart inspection systems, the Jahaziya risk platform, farm certification, a guidance app; AI water meters on 80 farms in Al Wathba | Registered farms and installed devices | The page I read does not mention satellite monitoring. Farm Watch could feed the same inspection work, not replace it |
| Variety database | ADAFSA, Zayed For Good Foundation and Khalifa International Award (April 2026) [11] | AI database of more than 130 date palm varieties | Varieties, not farm condition | Unrelated to canopy change |


## What is different (and what is not)
Not new: using NDVI or greenness from Sentinel-2 to look at crops. EOS and others do this well at field level.

What I could not find in the sources above, and what Farm Watch offers:
1. **Dated loss.** Each collapsed block is tied to the winter it was lost by, with a sudden or gradual label, and loss in 2022 is handled separately because that winter was low across the whole area.
2. **Region-wide, no registration.** Most of farm block in the Liwa oasis (2,010 blocks of 200 m), no registration needed.
3. **Prioritised inspection.** A transparent 0 to 100 score with its three parts shown, a ranked list, and a printable field pack.
4. **Recovery as well as loss.** The lowest winter, how much of the drop has come back, and a clear statement that all 23 collapsed blocks are still low.
5. **A ground-check loop.** Public, clearly unreviewed field checks with a review flag, so inspectors can compare the satellite with what they saw.
6. **Honest testing.** A blind check against historical imagery, with its failures published.
7. **Free, open, bilingual.** English and Arabic, open data, code in the repository.

## What it does not do
It does not name a cause, measure salinity, count palms, or replace a visit. It cannot tell a failed farm from a rotated or fallow field. A rise in greenness is not proof of repair.

## Other Tatweer Edition 2 entries with similar methods
Concurrent hackathon entries, not prior art. Checked on 19 Dec 2026 from each project's public README, which may have changed since.

| Entry | What it does | How Farm Watch differs |
|---|---|---|
| WAHA (maazkhan-spec) | Sentinel-2 decline alerts for the Liwa crescent, 2017-2026, a "visit first" list and voice notes for farm workers | Farm Watch gives a dated loss year and sudden or gradual type per block, a priority score, recovery tracking, a printable field pack, and an imagery check of every flagged block |
| Palm Water Twin (ameerkanbar) | Satellite-guided watering schedules per plot | Aimed at irrigation volume, not at finding where canopy was lost |
| PALM Intelligence (Robel-Delelegn) | Per-palm inspection priorities for a farm the user registers | Per tree on registered farms; Farm Watch covers every mapped block with no registration |
| Desert Sentinel (robinheera) | Sentinel-2 change detection for dumping and digging in open desert | Same family of method, but it deliberately excludes farm plots |


**Before this hackathon I found no free public tool giving dated farm canopy loss for the Liwa oasis. Some Edition 2 entries now overlap (see above). NDVI itself is not new.**

## Sources
1. [Why Al Ain palm trees are being monitored by artificial intelligence, The National (Jan 2021)](https://www.thenationalnews.com/uae/environment/why-al-ain-palm-trees-are-being-monitored-by-artificial-intelligence-1.1148673)
2. [Detecting and mapping mature, medium and young age date palms in the UAE, UAE University (2021)](https://research.uaeu.ac.ae/en/publications/detecting-and-mapping-mature-medium-and-young-age-date-palms-in-t/)
3. [Investigating Biomass and Water Productivity in the UAE: Al Ain Oases, ISPRS Annals (2025)](https://isprs-annals.copernicus.org/articles/X-G-2025/41/2025/isprs-annals-X-G-2025-41-2025.pdf)
4. [EOS Crop Monitoring](https://eos.com/products/crop-monitoring/)
5. [How MapMyCrop is securing the future of farming, YourStory (Jan 2025)](https://yourstory.com/2025/01/mapmycrop-agritech-startup-farming-with-satellite-powered-insights)
6. [AI-powered platform to help UAE farmers detect crop diseases, Khaleej Times (Dec 2023)](https://www.khaleejtimes.com/uae/ai-powered-platform-to-help-uae-farmers-detect-crop-diseases)
7. [Millions of date palms were dying. This founder built AI to find the threat, Gulf News](https://gulfnews.com/business/my-business-millions-of-date-palms-were-dying-this-founder-built-ai-to-find-the-threat-1.500614153)
8. [Date palm farms are being destroyed. Can this AI-powered device save them?, Fast Company Middle East](https://fastcompanyme.com/technology/date-palm-farms-are-being-destroyed-can-this-ai-powered-device-save-them/)
9. [ADAFSA empowering farmers to adopt sustainable practices, Abu Dhabi Media Office (Dec 2024)](https://www.mediaoffice.abudhabi/en/environment/abu-dhabi-agriculture-and-food-safety-authority-empowering-farmers-to-adopt-sustainable-practices-and-support-food-security-in-abu-dhabi/)
10. [AI-powered Smart Metre project launched in Abu Dhabi, Vertical Farm Daily (Dec 2025)](https://www.verticalfarmdaily.com/article/9795087/ai-powered-smart-metre-project-launched-in-abu-dhabi/)
11. [UAE launches AI platform to protect date palm varieties, Gulf News (Apr 2026)](https://gulfnews.com/uae/environment/uae-launches-first-ai-powered-platform-to-map-and-protect-date-palm-varieties-1.500513388)
