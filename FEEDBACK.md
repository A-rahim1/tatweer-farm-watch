# Feedback overview

Milestone 3 asks for the working core to be tested with at least 2 real people. This page summarises all feedback received. The raw evidence (videos, screenshots, answers) is in [Evidence/](./Evidence/). The task script and change log are in [TESTING.md](./TESTING.md).

> **Demo notice:** field checks shown on the live site, including those made during these sessions, are for demonstration only. They are a simulation, not real inspections. See the [README](./README.md#demo-data-and-simulation-notice).

## At a glance
| Source | Date | Who | What they did | Result | Evidence |
|---|---|---|---|---|---|
| Tester A (Session 1) | 11 Dec 2026 | Anonymous. BSc Agribusiness student | 8 tasks, then follow-up questions | 8 of 8 tasks without help. Usefulness **4.5/5** | [Evidence/TesterA](./Evidence/TesterA/) |
| Tester B (Session 2) | 15/12/2026 | Anonymous. Undergraduate student | Screen-recorded 5-step walkthrough, then 8 questions | Answered all 8 questions correctly for what the site shows. Usefulness **4.9/5** for inspectors | [Evidence/TesterB](./Evidence/TesterB/) |
| Written expert review (Feedback 1) | 11 Dec 2026 | Same person as Tester A | Read the live site, sent comments | 6 points, all acted on (see below) | [TESTING.md](./TESTING.md#expert-feedback) |
| University review | 17 Dec 2026 | Ajita Nayar, Co-Chair, UNESCO Chair, Curtin University Dubai | Reviewed the project, sent 3 points | Demo checks labelled; farmer advice is a next step | [partnership/](./partnership/ajita-nayar-feedback.md) |
| Al Dhafra entities (ADAFSA, EAD, UAEU, ICBA and others) | Requests sent 7 Dec | n/a | n/a | No replies recorded yet | `partnership/` |

## What both testers agreed on
1. **Inspectors are the main users.** Tester A: "For inspector, definitely helpful." Tester B: "Definitely inspector would use this." Both saw owners as a secondary group.
2. **The core flow is understandable without help.** Both read the purpose of the map, the ranking, the loss year and type, and the recovery status correctly.
3. **Ground data is what is missing.** Tester A: "Ground level data." Tester B: trust grows "once actual on field inspection data become available." This is why the field-check form and field pack exist.

## What we changed because of feedback
| Feedback | Change | Date |
|---|---|---|
| A: green score and "collapsed" need plain definitions | Definitions added to the overview (English and Arabic) | 11 Dec |
| A: example coordinate was not inside any farm block | Example changed to 23.15, 53.74 (block #959) | 11 Dec |
| A, expert review: rank blocks to visit first, with reasons | Inspection priority score with breakdown, ranked CSV | 11 Dec |
| A, expert review: link satellite flags to field visits | Field-check form per block, "not yet reviewed" flag, results on the map, printable field pack | 12 Dec |
| A, expert review: show recovery as well as decline | Recovery status per block (lowest winter, share of the drop regained) | 12 Dec |
| A, expert review: do not call low-vegetation land "abandoned" | No "abandoned" label; the site says "still degraded" and that the satellite cannot name a cause | 11 Dec |
| B: the two map views took a close look to understand, but more text risks clutter | No change for now. Revisit if more people find it unclear | n/a |

## Ratings
| Tester | Rating | Condition they gave |
|---|---|---|
| A | 4.5 / 5 | "for actual inspection purposes"; missing ground level data |
| B | 4.9 / 5 | Satellite-only today; "perfect" once field inspection data exists |

## Limits (please read)
- **Only two testers**, both tested remotely. Ratings are self-reported and are not a measure of accuracy. Accuracy is covered separately by the blind check in `validation/`.
- **Tester A and the written expert review are the same person**, so the three items above come from two people, not three.
- **Neither tester is known to be a working ADAFSA or EAD inspector.** Both tester are university student. Feedback from a real inspector or farm owner is still wanted.
- **The field-check data on the site is simulated.** The loop works, but no real inspector has used it.
- Tester A's expert review was written informally and tidied into a summary with ChatGPT; the points are a summary, not a verbatim quote.

## Permissions and privacy
Both testers agreed to their answers and chat screenshots being kept in this public repo anonymously. Names, IDs and profile pictures are hidden. Photos of people were never requested.
