# Blind check round 2: rules (commit before labelling)

**Sample:** the `collapsed` blocks not checked in round 1 and the same number of
random not-flagged blocks (seed 20261211), shuffled. Squares are named R2-01
onwards so the block number is hidden. Script: `pipeline/round2_sample.py`.

**Imagery:** Google Earth Pro historical imagery.
- Before: the image closest to January 2021, dated between January 2019 and December 2021.
- After: the newest image, dated January 2024 or later.
- If either is missing or too unclear, label `cannot_judge`.

**Labels** describe plant cover inside the whole yellow square:
- `green`: plants cover more than half of it
- `sparse`: plants cover from about a tenth to half
- `bare`: plants cover less than about a tenth

**part_lost:** `yes` if a section of about a quarter of the square or more had
plants before and has none after. Otherwise `no`.

**Main result (same rule as round 1):** visible loss = the label steps down.
**Second result:** label steps down or part_lost is `yes`.
Both are reported, with the number of `cannot_judge` squares, whatever they show.

**Blindness:** the labeller does not open the Farm Watch site, lists or data
while labelling. Limit: the labeller built the tool and may recognise places
seen before. Labels are committed before they are compared with the flags.
