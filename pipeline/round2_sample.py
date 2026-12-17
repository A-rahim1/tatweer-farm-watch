"""Build the round 2 blind-check files. Run from the repo root:
    python pipeline/round2_sample.py
Sample: every `collapsed` block not checked in round 1, plus the same number of
random not-flagged blocks not checked in round 1 (seed 20261211), shuffled.
No answer key is written and no flag is printed."""
import csv, json, os, random

SEED = 20261211
blocks = json.load(open("docs/data/blocks.geojson", encoding="utf-8"))["features"]
with open("validation/validation_30.csv", newline="") as f:
    done = {int(r["id"]) for r in csv.DictReader(f)}
by_id = {b["properties"]["id"]: b for b in blocks}
left = sorted(i for i in by_id if i not in done)
flagged = [i for i in left if by_id[i]["properties"]["flag"] == "collapsed"]
others = [i for i in left if by_id[i]["properties"]["flag"] != "collapsed"]
rng = random.Random(SEED)
sample = flagged + rng.sample(others, len(flagged))
rng.shuffle(sample)

os.makedirs("validation/round2", exist_ok=True)
marks, rows = [], []
for n, i in enumerate(sample, 1):
    ring = by_id[i]["geometry"]["coordinates"][0]
    lon = sum(p[0] for p in ring[:4]) / 4
    lat = sum(p[1] for p in ring[:4]) / 4
    name = f"R2-{n:02d}"
    coords = " ".join(f"{x},{y},0" for x, y in ring)
    marks.append(
        f"<Placemark><name>{name}</name><styleUrl>#s</styleUrl>"
        f"<LookAt><longitude>{lon:.5f}</longitude><latitude>{lat:.5f}</latitude>"
        f"<range>700</range><tilt>0</tilt><heading>0</heading></LookAt>"
        f"<MultiGeometry><Point><coordinates>{lon:.6f},{lat + 0.00125:.6f},0</coordinates></Point>"
        f"<LineString><tessellate>1</tessellate><coordinates>{coords}</coordinates></LineString>"
        f"</MultiGeometry></Placemark>")
    rows.append([name, "", "", "", "", "", ""])

with open("validation/round2/round2_squares.kml", "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2">'
            '<Document><name>Round 2 blind check</name><Style id="s"><IconStyle><scale>0</scale></IconStyle>'
            '<LineStyle><color>ff00ffff</color><width>3</width></LineStyle></Style>'
            + "".join(marks) + "</Document></kml>")
with open("validation/round2/label_sheet_round2.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["square", "before_date", "label_before", "after_date", "label_after", "part_lost", "notes"])
    w.writerows(rows)
print(f"{len(sample)} squares written ({len(flagged)} of one group, {len(flagged)} of the other)")
