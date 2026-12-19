# Judges' file: what works, how, and what is real

Farm Watch Al Dhafra. Tatweer Hackathon Edition 2, Track 1 (Environment). The criteria table in the [README](./README.md#judges-guide) links to everything; this file holds the technical proof in one place.

## Try it in 2 minutes
1. Open the [live site](https://a-rahim1.github.io/tatweer-farm-watch/). The overview shows the map, the winter slider and the top 5 blocks to inspect.
2. Open [block #543](https://a-rahim1.github.io/tatweer-farm-watch/#block=543): loss year, priority breakdown, recovery, neighbours.
3. Click "Change since 2020-21" to colour the map by change. Use the language button for Arabic.
4. In the overview, choose Top 5 and "Print field pack" for the printable site-visit sheets.
5. [Demo video (3 min)](https://drive.google.com/file/d/1viFjKvgVAadxVqEWXwbDrH2WevJ6xwJ5/view?usp=sharing)

## How it works
```mermaid
flowchart LR
  A["Sentinel-2 L2A images<br/>Element84 Earth Search, free"] --> B["pipeline/farm_blocks_v2.ipynb<br/>winter median NDVI, cloud mask,<br/>farm mask, 200 m blocks, flags"]
  B --> C["data/block_stats.csv<br/>data/blocks.geojson"]
  C --> D["pipeline/dating.py<br/>loss year, sudden or gradual,<br/>ranked inspection list"]
  D --> E["docs/data/blocks.geojson<br/>docs/data/inspection_list.csv"]
  E --> F["docs/index.html (static site)<br/>priority score, recovery,<br/>neighbours, report, field pack"]
  F <--> G["Supabase<br/>field checks and photos"]
  H["Google Earth Pro imagery<br/>hand labels"] --> I["validation/<br/>compared with the flags"]
  C --> I
```

## Technical notes
**Pipeline (Python, run in Google Colab).** For each winter (December to February) 2020 to 2026 the notebook takes Sentinel-2 scenes, keeps clear-sky pixels, reads each scene's reflectance offset from its metadata and computes a median NDVI. Farm pixels are found from the 75th percentile NDVI over time. The area is cut into 200 m blocks (20 by 20 pixels), kept if at least half is farm. Each block gets a green score per winter. A block is flagged `collapsed` when its canopy has fallen by at least half since 2020-21 (measured above the bare-sand level), after subtracting the median change of the whole area. Winter 2022 reads low everywhere for an unexplained reason and is not used.

**Dating (`pipeline/dating.py`).** For flagged blocks, the loss year is the first winter after 2021 from which every later usable winter stays at or below the midpoint between the early and late level. A loss is "sudden" if the largest single step is at least 60% of the total drop, otherwise "gradual". The script writes the ranked inspection list and adds `loss_year` and `loss_type` to the map data.

**Website (`docs/index.html`).** One static file, no build step, with Leaflet and Chart.js bundled in `docs/vendor/`. The inspection priority score (`computePriority`), recovery status (`computeRecovery`, `recov`) and the printable field pack (`printPack`) are computed in the browser from the data files. English and Arabic (right-to-left) are both supported.

**Field checks.** The form posts to a Supabase table through its REST API using the publishable key in `docs/config.js` (public by design). Database rules let the public insert only unreviewed, visible rows and read only visible rows; the optional private contact column is never readable from the site. Photos are resized to JPEG in the browser, which removes location data. If `config.js` is empty the whole field-check section hides and the rest of the site works.

**Run the site locally:** `cd docs` then `python -m http.server 8000` and open http://localhost:8000. (Field checks sent from a local copy go to the same demo database.)

**Rebuild the data:**
1. Open `pipeline/farm_blocks_v2.ipynb` in Google Colab and run all cells (the download takes 10 to 30 minutes). It produces `block_stats.csv` and `blocks.geojson`.
2. Copy `blocks.geojson` to `docs/data/blocks.geojson`, then run `python pipeline/dating.py` from the repo root.
3. Do not change the bounding box in the notebook: block numbers come from the grid, and the validation and share links depend on them.

**Check the checks:** `pipeline/validate.py` compares the first hand-labelled sheet with the flags. `pipeline/round2_sample.py` regenerates the second sample exactly (fixed seed 20261211). Results: [validation/validation_results.md](./validation/validation_results.md).

## What is new, and where to see it
NDVI itself is not new. What this adds for Liwa:
- **A dated loss for each flagged block, with sudden or gradual type:** `date_loss` and `loss_type` in `pipeline/dating.py`; shown on every block page as "Lost by winter".
- **Change measured against the whole area, not just against the block's own past:** the `score` function in the notebook (the `rel_adj` value).
- **A ranked inspection priority** from severity, persistence and difference from neighbours: `computePriority` in `docs/index.html`; shown in the "Inspection priority" panel.
- **Recovery tracking** that separates "still low" from "recovering": `computeRecovery` in `docs/index.html`.
- **A loop from flag to site visit and back:** printable field pack (`printPack`) and the field-check form (`renderFC`).
- **A check against independent imagery, including its failures:** a softer "watch" level failed (0 of 6) and was removed; see `validation/`.

What else exists, including similar hackathon entries: [WHAT_EXISTS.md](./WHAT_EXISTS.md).

## What is real, and what is demo
| Part | Status |
|---|---|
| Sentinel-2 imagery, block scores, flags, loss years, inspection list | Real, from public data, for real Liwa coordinates |
| Priority score and recovery status | Real calculations on that data. The priority weights are a starting choice and are not tuned. Recovery is not validated on the ground |
| Imagery check (20 of 23 flagged blocks, 4 of 29 others) | Real, labelled by the author in Google Earth Pro. Small, partly judged after the comparison for the first 30 blocks. Not field validation |
| Two tester sessions and a university review | Real, recorded or saved in [Evidence/](./Evidence/) and [partnership/](./partnership/) |
| **Field checks on the live site** | **Demo entries (a simulation, allowed by the organisers).** No inspector or farmer has used the form. "Reviewed" means the team confirmed an entry is genuine; no entry is evidence about a flag |
| Field pack | Real PDF output, verified on screen; not tried on a physical printer |
| Cause of any loss, salinity | Not measured. The satellite shows canopy only |

## Repository history
30+ commits from 6 to 19 December 2026, all from the registered team member. The history shows the early prototype, the fixes after testing (definitions, example coordinate, priority score, field checks, recovery, field pack) and the later checks.
