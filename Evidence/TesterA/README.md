# Tester A: Session 1

## Summary
| | |
|---|---|
| Date | 11 Dec 2026 |
| Tester | Anonymous (asked not to be named). BSc Agribusiness student (agricultural resource management) at a UAE university. The same person gave the written expert feedback ("Feedback 1") in [FEEDBACK.md](../../FEEDBACK.md) |
| Format | Remote. Tasks sent by message; answers and screenshots sent back |
| Device and language | Laptop, English |
| Version tested | The site as of the morning of 11 Dec |
| Result | **8 of 8 tasks done without help** |
| Usefulness rating | **4.5 / 5** "for actual inspection purposes" |
| Permission | Agreed to his answers and screenshots being kept in the repo without his name, ID or profile picture |

**Video of the session:** https://drive.google.com/file/d/11y5GmiCCW9O6AFQgSr_Gd-eE1zMU8YOS/view?usp=sharing

## Tasks and results
The tester was given only the site link: https://a-rahim1.github.io/tatweer-farm-watch/

| # | Task | Done without help? | What they said or did |
|---|---|---|---|
| 1 | In your own words, what does this map show? | Yes | "It shows how the greenery across farming areas in Liwa changed from 2020 to 2026. This could be useful for identifying farm that needs inspection." |
| 2 | Find the 5 blocks with the worst loss | Yes | Read them from the ranked list: #543, #1338, #542, #63, #678 |
| 3 | Open the worst one. When was the canopy lost, sudden or gradual? | Yes | "#543 in 2024, sudden canopy loss" |
| 4 | Did this block fall more than its neighbours? | Yes | Neighbour median went from 86 to 78, while #543 went from 100 to 34 |
| 5 | Find the farm at 23.147, 53.74 | Yes | No block contains that point, so the site opened the nearest block, #992, about 138 m away. **Problem found:** our own example coordinate was not inside a farm block |
| 6 | Show what the area looked like in winter 2021 | Yes | Moved the slider to 2021 |
| 7 | Get a report you could hand to an inspector | Yes | Used Print and saved block #543's report as PDF |
| 8 | Download the full list of flagged blocks | Yes | Downloaded the CSV and opened it in Excel |

## Follow-up questions and answers (by message)
| Question | Answer |
|---|---|
| What was confusing? | "Nothing in particular tbh. But i think for general viewers it's worth clarify what green score actually mean and what collapsed refer to." |
| Would this help someone who inspects farms or owns one? | "For inspector, definitely helpful. They can monitor without physical visit to each farm and decide which farm needs to be checked first and later. For owner, it can help them understand how their land change over time or for new owner to see before they buy, although i think still they would need more farm specific information." |
| What is missing? | "Ground level data. Smtg like an inspector visit the farm and later an option to update information in the platform with photos and stuff would be cool." |
| Rate it 1 to 5 for usefulness | 4.5 out of 5 "for actual inspection purposes. Concept is useful and valuable, the only missing is as i said about ground level data." |
| May I quote you in the public repo? | Yes, without his name, ID or profile picture |

## What we changed because of this session
| Problem | Change | Date |
|---|---|---|
| Green score and "collapsed" were not explained for general viewers | Plain definitions added under the counts on the overview (English and Arabic) | 11 Dec |
| The example coordinate 23.147, 53.74 is not inside any farm block | Example changed to 23.15, 53.74, which is inside block #959 (site hints and the task script) | 11 Dec |
| "Missing: ground level data" | Field-check form per block (with photo, "not yet reviewed" flag, private contact), results on the map, and a printable field pack | 12 Dec |

The full change log is in [TESTING.md](../../TESTING.md).

## Notes
- Any field check on the live site is a demo entry, not a real inspection. See the main [README](../../README.md#demo-data-and-simulation-notice).

## Screenshots
Add all screenshots of this session to the `screenshots/` folder next to this file. Then replace each placeholder line below with the image line shown after it.

![A-01](screenshots/1.jpeg)

![A-02](screenshots/2.jpeg)

![A-03](screenshots/3.jpeg)

![A-04](screenshots/4.jpeg)

![A-05](screenshots/5.jpeg)

![A-06](screenshots/6.jpeg)