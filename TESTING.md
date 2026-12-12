# User testing

Milestone 3 needs the working core tested with at least 2 real people. Each session follows the same script so results can be compared.

## Session script (about 15 minutes, phone or laptop)

Given only the link: https://a-rahim1.github.io/tatweer-farm-watch/

| # | Task  | Done without help? | Time | What they said or got stuck on |
|---|---|---|---|---|
| 1 | "In your own words, what does this map show?" | | | |
| 2 | "Find the 5 blocks with the worst loss." | | | |
| 3 | "Open the worst one. When was the canopy lost, and was it sudden or gradual?" | | | |
| 4 | "Did this block fall more than its neighbours?" | | | |
| 5 | "Find the farm at 23.15, 53.74." | | | |
| 6 | "Show what the area looked like in winter 2021." | | | |
| 7 | "Get a report you could hand to an inspector." | | | |
| 8 | "Download the full list of flagged blocks." | | | |

Follow up ask:
1. What was confusing?
2. Would this help someone who inspects farms or owns one? Why or why not?
3. What is missing?
4. Rate it 1 to 5 for usefulness.
5. May I quote you (with your name or anonymously) in the public repo?

## Sessions

### Session 1
- Date: 11 Dec 2026
- Tester: anonymous (asked not to be named; the same reviewer as Feedback 1 below). Background: BSc Agribusiness student (agricultural resource management) at UAE university.
- Device and language: laptop, English. Remote: tasks sent by message, answers and screenshots sent back (screenshots in `testing/session1/`, name and profile picture hidden).
- Version tested: the site as of 11 Dec morning.

#### Video of tester using site : https://drive.google.com/file/d/11y5GmiCCW9O6AFQgSr_Gd-eE1zMU8YOS/view?usp=sharing

| # | Task | Done without help? | What they said or got stuck on |
|---|---|---|---|
| 1 | What does the map show? | Yes | "It shows how the greenery across farming areas in Liwa changed from 2020 to 2026. This could be useful for identifying farm that needs inspection." |
| 2 | Find the 5 worst blocks | Yes | Read them straight from the ranked list: #543, #1338, #542, #63, #678 |
| 3 | When was the worst lost, sudden or gradual? | Yes | "#543 in 2024, sudden canopy loss" |
| 4 | Did it fall more than neighbours? | Yes | Neighbour median went from 86 to 78, while #543 went from 100 to 34 |
| 5 | Find the farm at 23.147, 53.74 | Yes | No block contains that point; the site opened the nearest block, #992, about 138 m away. **Issue: our own example coordinate is not inside a farm block.** |
| 6 | Show winter 2021 | Yes | Moved the slider to 2021 |
| 7 | Get a report for an inspector | Yes | Used Print, saved as PDF (block #543 report) |
| 8 | Download the flagged list | Yes | Downloaded the CSV and opened it in Excel |

- Result: 8 of 8 tasks completed without help.
- Follow-up answers (by message):
  - Confusing: "Nothing in particular tbh. But i think for general viewers it's worth clarify what green score actually mean and what collapsed refer to."
  - Helpful? "For inspector, definitely helpful. They can monitor without physical visit to each farm and decide which farm needs to be checked first and later. For owner, it can help them understand how their land change over time or for new owner to see before they buy, although i think still they would need more farm specific information."
  - Missing: "Ground level data. Smtg like an inspector visit the farm and later an option to update information in the platform with photos and stuff would be cool."
  - Usefulness: 4.5 out of 5 "for actual inspection purposes. Concept is useful and valuable, the only missing is as i said about ground level data." 
- Permission: agreed to his answers and screenshots being kept in the repo, without his name, id or profile picture.

### Session 2
- Date:
- Tester, background:
- Device and language:
- Results:
- Quote (with permission):
- Rating:

## Expert feedback

### Feedback 1: 11 Dec 2026
- Reviewer: anonymous (asked not to be named or contacted). Background: BSc Agribusiness student (agricultural resource management) at a UAE university.
- How: looked at the live site and sent written comments by message. Not a timed task session.
- Note: the original messages were informal; I used ChatGPT to tidy them into a readable summary. The points below are a summary of his comments, not a verbatim quote.

Main points:
1. Position Farm Watch as an inspection and decision-support tool, not another farm-monitoring platform, because crop-health services already exist.
2. An inspector cannot visit every farm, so give a ranked list of blocks to visit first, and for each block show how long it has declined, how much was lost, whether neighbours show the same, and why it was prioritised.
3. Connect satellite flags with field inspections: let an inspector record what they found, add photos and mark whether the detection was correct. The satellite cannot tell the cause; the visit can.
4. Monitor recovery as well as decline (declining, persistently degraded, recovering).
5. Do not call every low-vegetation area abandoned; replanting, clearing or temporary damage are possible. Separate a major decline from areas degraded for several years, and verify before calling a farm abandoned.
6. Do not build a full farm-management system; focus on where to look, what to investigate, and whether it improves.

What I did with it:

| Point | Action | Status |
|---|---|---|
| 1, 6 | Repositioned as regional screening and inspection priority (site text, README) | Done 11 Dec |
| 2 | Inspection priority score with breakdown (severity, persistence, fall beyond neighbours) and rank; ranked CSV | Done 11 Dec |
| 3 | Field-check form per block, results shown on the map | Done 12 Dec: form with photo, review flag, private contact, paged list, map triangles |
| 4 | Status since loss: first "still degraded" or "recovering", then replaced on 12 Dec by recovery monitoring (lowest winter, share of drop regained). "Declining" not added: that is the old "watch" level, which failed the blind check (0 of 6) | Done 12 Dec |
| 5 | No "abandoned" label. The site says "still degraded" and that the satellite cannot tell the cause | Done 11 Dec |

## What changed because of testing

| Date | Problem a tester hit | Change made | Commit |
|---|---|---|---|
| 11 Dec | Session 1: "worth clarifying what green score actually means and what collapsed refers to" | Plain definitions of "green score" and "collapsed" added to the overview, under the counts (English and Arabic) | |
| Field-check form per block | Done 12 Dec |
| 11 Dec | Session 1, task 5: the example coordinate shown on the site (23.147, 53.74) is not inside any farm block, so it opened the nearest block 138 m away | Example changed to 23.15, 53.74, which falls inside block #959 (English and Arabic hints, and task 5 of this script) | |
