# Validation: satellite flags vs hand-labelled imagery (first 22 blocks)

## Method
1. The program scored about 2,010 farm blocks (200 m squares, about 4 ha) in the Liwa area. It compared the average winter canopy index of 2020-21 with 2025-26 and flagged blocks as `collapsed`, `watch` or `stable`.
2. A sample of 30 blocks was chosen: the 12 biggest drops, 6 from the next group, and 12 random from the rest, then shuffled. **This is not a random sample of all blocks**, so the numbers below are not rates for the whole area.
3. The author labelled the oldest and newest Google Earth Pro imagery for each block as `green`, `sparse` or `bare`, **without seeing the program's flag**. 22 of the 30 blocks were labelled before this comparison; 8 were not labelled and are excluded.
4. A block counts as a **visible loss** if its label steps down (green to sparse, sparse to bare, or green to bare).

## Result (22 labelled blocks)
| | Visible loss | No visible loss |
|---|---|---|
| Flagged `collapsed` (9) | 6 | 3 |
| Flagged `watch` (5) | 0 | 5 |
| Flagged `stable` (8) | 1 | 7 |

- Of the 9 blocks flagged `collapsed`, 6 (67%) showed a visible loss in imagery.
- Of the 7 blocks with a visible loss, 6 (86%) were flagged `collapsed`; 1 was missed (block 191, where the upper part of the plot was cleared but the rest was not).
- None of the 5 `watch` blocks showed a visible loss on the 3-level scale, so `watch` is not reliable yet.

## Limits (read before quoting any number)
- 22 blocks is a small sample, and it is stratified, so these are not population rates.
- The 3-level labels are coarse. Notes for blocks 492 and 1496 describe interior palm rows cleared or reduced to scattered shrubs, but both were labelled sparse to sparse, so they count as "no loss" above. Labels were not changed after seeing the flags.
- Block 770 was cleared bare in 2022 and replanted by 2026, so a temporary clearing can look like a loss in the satellite index but not in the end-point labels.
- Block 1577 has no newest-image date, and block 1460 has no imagery newer than 2023, so neither is a clean 2020-21 vs 2025-26 comparison.
- Winter 2022 reads low across the whole area and is not used in the baseline.
- The satellite measures canopy greenness, not salinity or the cause of any loss.

## Per-block table
| n | block | before | after | visible loss | program flag | baseline 2020-21 | recent 2025-26 |
|---|---|---|---|---|---|---|---|
| 1 | 1129 | sparse | bare | yes | collapsed | 0.373 | 0.149 |
| 2 | 1577 | sparse | sparse | no | watch | 0.632 | 0.44 |
| 3 | 1888 | bare | bare | no | collapsed | 0.437 | 0.156 |
| 4 | 543 | green | sparse | yes | collapsed | 0.758 | 0.301 |
| 5 | 1531 | sparse | bare | yes | collapsed | 0.548 | 0.257 |
| 6 | 770 | sparse | sparse | no | collapsed | 0.485 | 0.212 |
| 7 | 1460 | sparse | green | no | stable | 0.227 | 0.511 |
| 8 | 1731 | sparse | sparse | no | stable | 0.352 | 0.289 |
| 9 | 191 | sparse | bare | yes | stable | 0.518 | 0.414 |
| 10 | 1114 | sparse | sparse | no | stable | 0.395 | 0.303 |
| 11 | 492 | sparse | sparse | no | watch | 0.379 | 0.237 |
| 12 | 1496 | sparse | sparse | no | watch | 0.404 | 0.267 |
| 13 | 1473 | sparse | sparse | no | watch | 0.284 | 0.205 |
| 14 | 1321 | sparse | bare | yes | collapsed | 0.401 | 0.145 |
| 15 | 565 | sparse | sparse | no | stable | 0.781 | 0.653 |
| 16 | 898 | sparse | sparse | no | collapsed | 0.371 | 0.177 |
| 17 | 1293 | green | green | no | stable | 0.637 | 0.642 |
| 18 | 1402 | sparse | sparse | no | stable | 0.381 | 0.441 |
| 19 | 889 | green | sparse | yes | collapsed | 0.584 | 0.268 |
| 20 | 120 | sparse | sparse | no | stable | 0.515 | 0.529 |
| 21 | 1389 | green | bare | yes | collapsed | 0.524 | 0.227 |
| 22 | 1904 | sparse | sparse | no | watch | 0.454 | 0.316 |

## Dating check (4 blocks)
Loss year from the script compared with Google Earth Pro historical imagery. "By winter N" means the first winter (Dec to Feb) from which the block stays low. 2022 is skipped, so "2023" covers 2021 to 2023.

| block | script | imagery | result |
|---|---|---|---|
| 1531 | by 2024, sudden | Mar 2024 large reduction, not yet bare; 2026 bare | consistent |
| 770 | by 2023, sudden | sparse 2021, bare 2022, mostly bare 2026 | consistent (2022 clearing is inside the window) |
| 543 | by 2024, sudden | only 2022 and 2026 images | consistent, date not testable |
| 1129 | by 2023, gradual | 2022 lightly sparse, 2026 bare | consistent, date not testable |

None of the 4 contradicted the script. This is a sanity check on 4 blocks, not an accuracy rate.