# Validation: satellite flags vs hand-labelled imagery (52 blocks)

## Result
A **major loss** means the label steps down (green to sparse, sparse to bare, or green to bare) **or** part of the plot was cleared.

| | Major loss | No major loss |
|---|---|---|
| Flagged `collapsed` (all 23) | 20 | 3 |
| Not flagged (29) | 4 | 25 |

**Whole-class drops only** (the stricter count):

| | Class drop | No class drop |
|---|---|---|
| Flagged `collapsed` (23) | 14 | 9 |
| Not flagged (29) | 2 | 27 |

How partial clearing was judged:
- **22 blocks of the second check:** the `part_lost` column (about a quarter of the square or more), a rule fixed before labelling. Flagged 10 of 11, not flagged 1 of 11.
- **30 blocks of the first check:** from written notes, counted **after** comparing with the flags (blocks 898 and 1359 flagged; 492 and 1496 not flagged), with no size threshold. This is weaker evidence. Flagged 10 of 12, not flagged 3 of 18.

The not-flagged blocks are a small, non-random selection, so these are not accuracy rates for the area.

## Method
1. The program compared the average winter canopy index of 2020-21 with 2025-26 for 2,010 blocks (200 m squares, about 4 ha).
2. Historical Google Earth Pro imagery for each block was labelled `green`, `sparse` or `bare` without seeing the program's flag.
3. **First check (30 blocks):** the 12 biggest drops, 6 from the next group and 12 random from the rest, shuffled. Oldest and newest imagery, label at the pin area.
4. **Second check (22 blocks):** the 11 flagged blocks not yet checked and 11 random not-flagged blocks (seed 20261211), block numbers hidden, whole-square labels. Rules, sample and script were committed before labelling: [round2/ROUND2_RULES.md](./round2/ROUND2_RULES.md). In these rules `green` means over half covered, `sparse` about a tenth to half, `bare` under a tenth.
5. The two checks used slightly different labelling rules and are added together for the headline.

## Notes and deviations
- The rules said labels would be committed before comparison. The comparison was run from the filled sheet before it was pushed to GitHub.
- Labels such as "High sparse" or "Very low sparse" are read as `sparse`.
- R2-02 (block 306, not flagged) has `part_lost` written as "barely noticeable". It is counted as no; counting it as yes would make the not-flagged partial result 2 of 11.
- In the first check, block 191 (not flagged) was a miss, and blocks 898, 1359, 492 and 1496 have notes of partial clearing that count only in the looser figure.
- Block 1888 was bare at the pin in every image, so its label could not show a loss.
- Block 770 was cleared in 2022 and replanted by 2026, so it does not count.
- Block 1577 has no newest-image date, block 1460 has no imagery after 2023, and some "before" images are from 2019.
- The labeller built the tool and may recognise places seen before.
- The satellite measures canopy greenness, not salinity or the cause of any loss. This is not field validation.

## Dating check (4 blocks)
| block | script | imagery | result |
|---|---|---|---|
| 1531 | by 2024, sudden | Mar 2024 large reduction, not yet bare; 2026 bare | consistent |
| 770 | by 2023, sudden | sparse 2021, bare 2022, mostly bare 2026 | consistent |
| 543 | by 2024, sudden | only 2022 and 2026 images | consistent, date not testable |
| 1129 | by 2023, gradual | 2022 lightly sparse, 2026 bare | consistent, date not testable |

None of the 4 contradicted the script. This is a sanity check, not an accuracy rate.

## Per-block: first check
Data: [validation_30.csv](./validation_30.csv)

| block | flag | before | after | clear loss |
|---|---|---|---|---|
| 1129 | collapsed | sparse | bare | yes |
| 1577 | watch | sparse | sparse | no |
| 1888 | collapsed | bare | bare | no |
| 543 | collapsed | green | sparse | yes |
| 1531 | collapsed | sparse | bare | yes |
| 770 | collapsed | sparse | sparse | no |
| 1460 | stable | sparse | green | no |
| 1731 | stable | sparse | sparse | no |
| 191 | stable | sparse | bare | yes |
| 1114 | stable | sparse | sparse | no |
| 492 | watch | sparse | sparse | no |
| 1496 | watch | sparse | sparse | no |
| 1473 | watch | sparse | sparse | no |
| 1321 | collapsed | sparse | bare | yes |
| 565 | stable | sparse | sparse | no |
| 898 | collapsed | sparse | sparse | no |
| 1293 | stable | green | green | no |
| 1402 | stable | sparse | sparse | no |
| 889 | collapsed | green | sparse | yes |
| 120 | stable | sparse | sparse | no |
| 1389 | collapsed | green | bare | yes |
| 1904 | watch | sparse | sparse | no |
| 63 | collapsed | green | sparse-bare | yes |
| 121 | stable | sparse | sparse | no |
| 1014 | stable | sparse | green | no |
| 1106 | collapsed | sparse | bare | yes |
| 1001 | stable | sparse | sparse | no |
| 1103 | stable | green | green | no |
| 1359 | collapsed | sparse | sparse | no |
| 342 | watch | sparse | sparse | no |

## Per-block: second check
Data and notes: [round2/label_sheet_round2.csv](./round2/label_sheet_round2.csv)

| square | block | flag | before | after | clear loss | part_lost |
|---|---|---|---|---|---|---|
| R2-01 | 1201 | collapsed | sparse (2021-01) | sparse (2026-08) | no | yes |
| R2-02 | 306 | stable | green (2021-01) | green (2026-06) | no | barely noticeable |
| R2-03 | 1876 | collapsed | sparse (2021-01) | bare (2026-08) | yes | yes |
| R2-04 | 542 | collapsed | green (2021-01) | sparse (2026-08) | yes | yes |
| R2-05 | 602 | stable | sparse (2021-01) | sparse (2026-08) | no | no |
| R2-06 | 834 | stable | green (2021-01) | sparse (2026-08) | yes | no |
| R2-07 | 1521 | stable | sparse (2021-01) | sparse (2026-07) | no | no |
| R2-08 | 1823 | collapsed | sparse (2021-01) | sparse (2026-07) | no | yes |
| R2-09 | 1338 | collapsed | green (2019-06) | sparse (2026-07) | yes | yes |
| R2-10 | 678 | collapsed | green (2021-01) | sparse (2026-08) | yes | yes |
| R2-11 | 854 | stable | sparse (2021-01) | sparse (2026-08) | no | no |
| R2-12 | 1430 | collapsed | sparse (2021-01) | sparse (2026-07) | no | no |
| R2-13 | 1750 | collapsed | green (2021-01) | sparse (2026-07) | yes | yes |
| R2-14 | 897 | collapsed | sparse (2019-06) | bare (2026-08) | yes | yes |
| R2-15 | 1006 | stable | sparse (2019-06) | sparse (2026-08) | no | no |
| R2-16 | 1973 | collapsed | sparse (2019-06) | sparse (2026-08) | no | yes |
| R2-17 | 1304 | stable | sparse (2021-01) | sparse (2026-08) | no | no |
| R2-18 | 607 | stable | sparse (2021-01) | sparse (2026-08) | no | no |
| R2-19 | 1716 | stable | sparse (2021-01) | sparse (2026-07) | no | no |
| R2-20 | 217 | stable | sparse (2021-01) | sparse (2026-06) | no | no |
| R2-21 | 1518 | collapsed | sparse (2021-01) | sparse (2026-07) | no | yes |
| R2-22 | 263 | stable | sparse (2021-01) | sparse (2026-06) | no | no |
