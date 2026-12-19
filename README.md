<div align="center">

<img src="assets/logo.svg" width="64" alt="Farm Watch logo">

<h1>Farm Watch Al Dhafra</h1>

**Know which farms to inspect first.**<br>
A free, public map of dated farm canopy loss in the Liwa oasis, built from open Sentinel-2 satellite images.

<sub>Tatweer Hackathon Edition 2 · Track 1: Environment</sub>

<a href="https://a-rahim1.github.io/tatweer-farm-watch/"><img src="https://img.shields.io/badge/LIVE_MAP-2F6B45?style=for-the-badge" alt="Live map"></a>
<a href="https://drive.google.com/file/d/1viFjKvgVAadxVqEWXwbDrH2WevJ6xwJ5/view?usp=sharing"><img src="https://img.shields.io/badge/DEMO_VIDEO-1C1A17?style=for-the-badge" alt="Demo video"></a>
<a href="./Pitch_Deck.pdf"><img src="https://img.shields.io/badge/PITCH_DECK-B4532A?style=for-the-badge" alt="Pitch deck"></a>
<a href="./JUDGES.md"><img src="https://img.shields.io/badge/JUDGES_FILE-7A6A4A?style=for-the-badge" alt="Judges file"></a>
<a href="./FEEDBACK.md"><img src="https://img.shields.io/badge/USER_TESTING-4A5A50?style=for-the-badge" alt="User testing"></a>

<sub>English and Arabic</sub>

<img src="assets/cover_map.png" width="100%" alt="Map of the Liwa oasis coloured by change in green cover, 2020-21 to 2025-26">
<sub>Change in green cover, 2020-21 to 2025-26. Imagery: Esri, Maxar, Earthstar Geographics.</sub>

<table>
<tr>
<td align="center" width="20%"><h3>2,010</h3>farm blocks mapped,<br>4 ha each</td>
<td align="center" width="20%"><h3>23</h3>flagged, each dated<br>to a winter</td>
<td align="center" width="20%"><h3>20 of 23</h3>flags showed major loss on imagery, vs 4 of 29 others</td>
<td align="center" width="20%"><h3>2 + 1</h3>student testers on video, plus a university review</td>
<td align="center" width="20%"><h3>Free</h3>open data and<br>free hosting</td>
</tr>
</table>

<sub>Canopy only, not salinity or cause · one oasis (Liwa) · field checks on the site are demo entries · the imagery check is not field validation</sub>

</div>

**How it works:** free Sentinel-2 images → a green score for each 4 ha block, every winter → flag falls of half or more → rank by inspection priority → print a field pack, visit, record what you find.

## Judge's guide
**Detailed guide at [Judges.md](./JUDGES.md)**

| Criterion | Where to look |
|---|---|
| **Working MVP** | [Live site](https://a-rahim1.github.io/tatweer-farm-watch/) · [Block #543](https://a-rahim1.github.io/tatweer-farm-watch/#block=543) · [JUDGES.md](./JUDGES.md) (technical notes, data flow, what is real) · [Demo video (3 min)](https://drive.google.com/file/d/1viFjKvgVAadxVqEWXwbDrH2WevJ6xwJ5/view?usp=sharing) · [Pitch deck](./Pitch_Deck.pdf) · Try: open the top 5, click a block, open "Field pack" |
| **Problem and fit** | [The problem](#the-problem): ADAFSA inspected 7,513 farms in Al Dhafra, and inspectors cannot visit them all. Users: inspectors first, owners and managers second |
| **Evidence from real users** | [FEEDBACK.md](./FEEDBACK.md) (two testers, university review, what changed) · [Evidence/](./Evidence/) (recordings and screenshots) · [TESTING.md](./TESTING.md) · [Blind check against imagery](./validation/validation_results.md): 20 of 23 flagged blocks showed major loss, against 4 of 29 others (14 and 2 counting only whole-class drops) |
| **Novelty** | [WHAT_EXISTS.md](./WHAT_EXISTS.md): what exists, and how this differs |
| **Feasibility and impact** | [FEASIBILITY.md](./FEASIBILITY.md): who runs it, what it costs, who benefits |
| **Partnership (bonus)** | [University review, Ajita Nayar](./partnership/ajita-nayar-feedback.md). This is feedback received, not an agreement. No Al Dhafra entity has replied yet |
| **Limits** | Canopy only, not salinity or cause. One oasis. Field checks are demo entries. No field validation |

## Changes since Milestone 3
- **Blind check completed (17 Dec):** all 23 flagged blocks and 29 others are now checked (it was 12 flagged and 18 others). Result: 20 of 23 flagged blocks showed major loss, against 4 of 29 others. The rules and sample were committed before labelling ([validation/round2/](./validation/round2/)).
- **University review (17 Dec):** from Ajita Nayar, UNESCO Chair, Curtin University Dubai ([partnership/](./partnership/ajita-nayar-feedback.md)). Her request to label demo field checks clearly is done on the site.
- **Demo video and pitch deck added (18 Dec).**
- **`FEASIBILITY.md` and `JUDGES.md` added (19 Dec):** who runs it, what it costs, technical notes, data flow, and what is real versus demo.
- **README redesigned (19 Dec):** same content, easier to scan.

## The problem
- **Place:** Date farms across Al Dhafra, including the Liwa oasis (ADAFSA inspected about 2.35 million palms on 7,513 farms in the region).
- **Group:** Agriculture and environment inspectors, who cannot visit every farm, and owners and managers of small and family date farms.
- **Problem:** Farms decline quietly. By the time loss is noticed on the ground, it is often years old, and no one can say when it started.

## What this is
A free, public web map that uses open Sentinel-2 satellite images to show where green farm canopy in the Liwa oasis has fallen since winter 2020-21, in which winter it was lost by, and whether the loss was sudden or gradual.

- 2,010 farm blocks of 200 m (4 ha each), one green score per winter, 2020 to 2026.
- 23 blocks flagged as collapsed, each dated to a winter and ranked in a downloadable inspection list.
- Find a farm by coordinates or block number, compare it with neighbours within 1 km, and print a one-page report.
- **Field pack:** a printable PDF of the top 5, top 10 or all flagged blocks, in priority order. It has a cover list and one page per block with coordinates, a Maps link, the winter strip, and blank boxes for an inspector to fill in on site and enter afterwards. It needs no signal once printed.

Liwa farms are mostly date palms, but the satellite sees all green cover, not palms alone. It does **not** measure salinity and cannot tell the cause of a loss.

## How well it works
All 23 flagged blocks and 29 others were checked against historical imagery. 20 of the 23 flagged blocks showed a major loss (a whole class drop, or part of the plot cleared), against 4 of the 29 others. Counting only whole-class drops: 14 of 23 and 2 of 29. For the first 30 blocks, partial clearing was judged from notes after the comparison. This is a small imagery check, not field validation. A softer "watch" level failed the first check and was removed. Loss dating was checked on 4 blocks, none contradicted. Details: [`validation/validation_results.md`](./validation/validation_results.md).

## Testing and feedback
The working core was tested with two people in remote, screen-recorded sessions with written follow-up questions. Tester A finished 8 of 8 tasks without help and rated usefulness 4.5/5. Tester B finished the five-step walkthrough, answered all eight questions and rated usefulness 4.9/5 for inspectors, with the condition that real field data is added. Both ratings are self-reported from a very small sample.
- University review with a response to each point: [partnership/](./partnership/ajita-nayar-feedback.md)
- Overview of all feedback: [FEEDBACK.md](./FEEDBACK.md)
- Videos, screenshots and session write-ups: [Evidence/](./Evidence/)
- Task script and the changes it caused: [TESTING.md](./TESTING.md)

## Demo data and simulation notice
**Every field check shown on the live site is for demonstration only.** This includes the entries made by testers during user testing (for example notes marked "TEST - please ignore"). They are not inspections by ADAFSA, EAD or any other authority, and they show how the field-check loop would work once real inspectors use it. The satellite part (Sentinel-2 imagery, real Liwa coordinates, the flags and the inspection list) uses real public data.

The hackathon organisers confirmed by email that this is allowed: "If your solution depends on Al Dhafra locations or data, a simulation using real coordinates or public data is fine. Say that it is a simulation."

## Field checks and privacy
Field checks are public. The form asks people not to enter names or personal details and not to photograph people. An optional contact field is stored privately (the website's key cannot read it) and is used only to confirm a check is genuine. Photos are resized in the browser and lose their location data. The site uses Supabase's publishable key, which is public by design and limited by database rules; no secret key is in this repo.

## Status
See [STATUS.md](./STATUS.md).

## Repo layout
- `pipeline/` satellite processing and scoring (Python; notebook run in Google Colab)
- `data/` raw pipeline outputs (block statistics and the raw block map)
- `docs/` the website (static, served by GitHub Pages); `docs/data/` holds the data the site reads
- `validation/` how the flags were checked against historical imagery, including failures
- `JUDGES.md` technical notes, data flow, what is new, and what is real versus demo
- `FEEDBACK.md` overview of all tester and expert feedback; `Evidence/` videos, screenshots and write-ups of each test session; `TESTING.md` task script and changes made
- `partnership/` reviews and any letters from institutions (shared with permission)
- `AI_TOOLS.md` AI tools used and for what
- `WHAT_EXISTS.md` existing monitoring work and how this differs
- `FEASIBILITY.md` who runs it, what it costs, who benefits
- `Pitch_Deck.pdf` the 8-slide pitch deck
- `assets/` images used in this README

## Run the site locally
```
cd docs
python -m http.server 8000
```
Then open http://localhost:8000.

## Data and attribution
Contains modified Copernicus Sentinel data (2020-2026), accessed through the Element84 Earth Search open-data catalogue. Basemaps: Esri World Imagery and OpenStreetMap contributors. Libraries: Leaflet and Chart.js. Font: Readex Pro (SIL Open Font License, `docs/vendor/fonts/OFL.txt`).
