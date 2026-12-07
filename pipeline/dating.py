import pandas as pd
import json

df = pd.read_csv("data/block_stats.csv")
print(df.columns.tolist())
print(df.head(3))
print(df["flag"].value_counts())

USABLE = [2020, 2021, 2023, 2024, 2025, 2026]   # 2022 skipped: low everywhere

def date_loss(row):
    vals = {y: row[f"w{y}"] for y in USABLE}
    base = (vals[2020] + vals[2021]) / 2
    end = (vals[2025] + vals[2026]) / 2
    drop = base - end
    if drop <= 0:
        return None
    midpoint = base - 0.5 * drop
    for i, y in enumerate(USABLE):
        if y <= 2021:
            continue
        later = [vals[z] for z in USABLE[i:]]
        if all(v <= midpoint for v in later):
            return y
    return None

def loss_type(row):
    seq = [row[f"w{y}"] for y in USABLE]
    steps = [seq[i] - seq[i + 1] for i in range(len(seq) - 1)]
    drop = (seq[0] + seq[1]) / 2 - (seq[-2] + seq[-1]) / 2
    return "sudden" if max(steps) >= 0.6 * drop else "gradual"

flagged = df[df["flag"] == "collapsed"].copy()
flagged["loss_year"] = flagged.apply(date_loss, axis=1)
flagged["loss_type"] = flagged.apply(loss_type, axis=1)
print(flagged[["id", "baseline", "recent", "loss_year", "loss_type"]].to_string())
print(flagged["loss_year"].value_counts(dropna=False).sort_index())

flagged["drop"] = (flagged["baseline"] - flagged["recent"]).round(3)
flagged["map_link"] = flagged.apply(
    lambda r: f"https://www.google.com/maps?q={r['lat']},{r['lon']}&z=18&t=k", axis=1)
ranked = flagged.sort_values("drop", ascending=False)
ranked.insert(0, "rank", range(1, len(ranked) + 1))
out = ranked[["rank", "id", "lat", "lon", "baseline", "recent", "drop",
              "loss_year", "loss_type", "map_link"]]
out = out.rename(columns={"loss_year": "lost_by_winter"})
out.to_csv("docs/data/inspection_list.csv", index=False)
print(out.head(10).to_string())

gj = json.load(open("docs/data/blocks.geojson", encoding="utf-8"))
info = {int(r.id): (int(r.loss_year), r.loss_type) for r in flagged.itertuples()}
for f in gj["features"]:
    p = f["properties"]
    if p["id"] in info:
        p["loss_year"], p["loss_type"] = info[p["id"]]
json.dump(gj, open("docs/data/blocks.geojson", "w", encoding="utf-8"), separators=(",", ":"))
print(sum("loss_year" in f["properties"] for f in gj["features"]), "blocks dated")