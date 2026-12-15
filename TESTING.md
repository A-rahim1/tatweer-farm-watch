# User testing

Milestone 3 needs the working core tested with at least 2 real people. Two sessions were done, both remote and screen-recorded.

- Overview of all feedback: [FEEDBACK.md](./FEEDBACK.md)
- Videos, screenshots and answers per tester: [Evidence/](./Evidence/) ([Tester A](./Evidence/TesterA/), [Tester B](./Evidence/TesterB/))
- **Demo notice:** field checks on the live site, including the test entries made in these sessions, are for demonstration only (a simulation, allowed by the organisers). They are not real inspections.

## Session 1 script (about 15 minutes, phone or laptop)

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
- Device and language: laptop, English. Remote: tasks sent by message, answers and screenshots sent back (screenshots in `Evidence/TesterA/screenshots/`, name and profile picture hidden).
- Version tested: the site as of 11 Dec morning.
- Evidence: [Evidence/TesterA](./Evidence/TesterA/)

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
- Date: 15/12/2026
- Tester: anonymous. Background: Undergraduate student in UAE
- Device and language: Laptop, English. Remote: tasks sent by message, the tester screen-recorded about 4 minutes (face not recorded, name and profile picture hidden) and sent the video over WhatsApp, then answered 8 questions by text. Screenshots are in `Evidence/TesterB/screenshots/`.
- Version tested: the live site on the test date, including the priority score, recovery status, field checks and field pack added after Session 1.
- Evidence: [Evidence/TesterB](./Evidence/TesterB/)

#### Video of tester using site : https://drive.google.com/file/d/1MODwdZ_siyI9ZgPFVuz7sMBc7BAeU8Rc/view?usp=sharing

This session used a five-step walkthrough instead of the Session 1 task table, so it could cover the features added after Session 1: top-5 priority list and block page, the two map views, and the field check (finding "Not sure", note "TEST - please ignore", role "Student", contact box empty).

| # | Question | Understood? | What they said |
|---|---|---|---|
| 1 | What is the site for, and who for? | Yes | "I think its a map showing how greenery across farming area in Liwa changed over the years. Its helpful for farm inspector and owners too" |
| 2 | What does the big number next to each block mean? | Yes | "I think it is priority score out of 100, with 100 being most urgent to inspect." |
| 3 | Which winter did the canopy fall, and is it recovering? | Yes | "Block #543. Lost by 2024, sudden loss. Recovery section shows still low, so there is no significant recovery yet." |
| 4 | Do you understand the colours in "Change since 2020-21"? | Yes | Green gained greenery, beige no major change, orange and red lost, red the most. "Its great feature" |
| 5 | After submitting the field check, what did you expect? Was the form confusing? | Yes | "It should appear on the site, with not yet reviewed tag. It was simple and straightforward form." |
| 6 | How would you use the field-pack PDF on a farm visit? | Yes | "As a checklist. I can visiti each block, tick the options, note down observation. Its actually very useful with one page for each block." |
| 7 | Most confusing thing? Anything to remove? | n/a | "Nothing much tbh. Took me close look to understand both view of map, but honestly its pretty easy to understand. If you want to add, you can add explanations of both, but honestly it might get ovee congested with too much info. Current version is great" |
| 8 | Would an inspector or owner use it (1 to 5)? What would you need to see to trust the score? | n/a | "Definitely inspector would use this. Owner might use this, but i think this best for inspectors. 4.9/5 as current version completely rely on satellites, so once actual on field inspection data become available, this would be perfect" |

- Result: answers to questions 1 to 6 matched what the site shows. Nothing to remove.
- Rating: 4.9 out of 5 for inspectors.
- Trust: wants real field inspection data before fully trusting the score. Same point as Session 1.
- Permission: asked "May I quote your answer and keep ss of our chat anonymously for my project?" Answer: "Fine with me".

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

| Date | Problem a tester hit | Change made |
|---|---|---|
| 11 Dec | Session 1: "worth clarifying what green score actually means and what collapsed refers to" | Plain definitions of "green score" and "collapsed" added to the overview, under the counts (English and Arabic) |
| 11 Dec | Session 1, task 5: the example coordinate shown on the site (23.147, 53.74) is not inside any farm block, so it opened the nearest block 138 m away | Example changed to 23.15, 53.74, which falls inside block #959 (English and Arabic hints, and task 5 of the Session 1 script) |
| 12 Dec | Session 1: "missing: ground level data" | Field-check form per block (photo, review flag, private contact, paged list, map triangles), results on the map, printable field pack |
| 15 Dec | Session 2: the two map views took a close look to understand; the tester warned that more explanation could clutter the page | No change for now. Revisit if more people find the views unclear |

