# Feasibility and impact

## Who runs it
Today: the author. The site is static and the data is a file, so it needs no server of its own.
Proposed: one inspection team (for example at ADAFSA) uses the ranked list and field packs for one winter season. **No institution has agreed to this yet.** The pilot is a proposal, not an arrangement.

## What it costs
| Item | Cost |
|---|---|
| Satellite images (Sentinel-2, via the Element84 Earth Search catalogue) | Free, no account |
| Website hosting (GitHub Pages) | Free |
| Field-check database (Supabase) | Free tier at the current volume; a real deployment would need its limits checked |
| Yearly update | One run of the Colab notebook per winter (`pipeline/farm_blocks_v2.ipynb`), then `pipeline/dating.py`. Not automated yet |
| People | Inspector time for site visits, which Farm Watch is meant to direct, not add to |

## Who benefits
- **Inspectors:** a ranked list of where to look first, with the loss dated to a winter, and a printable pack for each visit.
- **Farm owners and managers:** can see how their block changed since 2020-21 and compare it with neighbours. Farmer-specific advice is not built; it needs date farming experts.
- **Al Dhafra as a region:** an open record of dated canopy change that anyone can re-run.

## What would have to be true for real use
1. An inspection team agrees to try the ranked list for one season.
2. Real field checks replace the demo entries, and each is reviewed by the team.
3. The flags are compared with what inspectors find on the ground. The current imagery check is not a substitute.
4. The yearly update is scheduled and someone owns it.

## Known limits
Canopy only, not salinity or cause. One oasis (Liwa) as of now. Score weights are a starting choice, not tuned. Winter 2022 reads low everywhere and is not used. Both testers were students.
