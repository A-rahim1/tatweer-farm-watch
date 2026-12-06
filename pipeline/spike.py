"""Farm Watch feasibility spike: NDVI time series for one small box.
Usage: python spike.py LAT LON [MAX_SCENES]
Untested draft: written without network access to the data hosts."""
import sys, csv
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
from pystac_client import Client
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

lat, lon = float(sys.argv[1]), float(sys.argv[2])
max_scenes = int(sys.argv[3]) if len(sys.argv) > 3 else 40
half = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0025
bbox = [lon - half, lat - half, lon + half, lat + half]

client = Client.open("https://earth-search.aws.element84.com/v1")
search = client.search(
    collections=["sentinel-2-l2a"], bbox=bbox,
    datetime="2023-01-01/2026-11-30",
    query={"eo:cloud_cover": {"lt": 30}}, max_items=max_scenes)
items = sorted(search.items(), key=lambda i: i.datetime)
print(f"Found {len(items)} scenes")

def scale_offset(asset):
    rb = (asset.extra_fields.get("raster:bands") or [{}])[0]
    return rb.get("scale", 0.0001), rb.get("offset", 0.0)

def read_band(href, shape=None):
    with rasterio.open(href) as src:
        b = transform_bounds("EPSG:4326", src.crs, *bbox)
        win = from_bounds(*b, transform=src.transform)
        kw = {}
        if shape:
            kw = {"out_shape": shape, "resampling": Resampling.nearest}
        return src.read(1, window=win, **kw).astype("float32")

rows = []
for it in items:
    try:
        red = read_band(it.assets["red"].href)
        nir = read_band(it.assets["nir"].href)
        scl = read_band(it.assets["scl"].href, shape=red.shape)
        rs, ro = scale_offset(it.assets["red"])
        ns, no = scale_offset(it.assets["nir"])
        red = red * rs + ro
        nir = nir * ns + no
        valid = np.isin(scl, [4, 5])          # vegetation or bare soil, no cloud
        if valid.mean() < 0.5:
            continue
        ndvi = (nir - red) / (nir + red + 1e-6)
        rows.append((it.datetime.date().isoformat(),
                     round(float(np.median(ndvi[valid])), 3),
                     round(float(valid.mean()), 2)))
        print(rows[-1])
    except Exception as e:
        print("skip", it.id, type(e).__name__, e)

with open("ndvi.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["date", "median_ndvi", "valid_fraction"]); w.writerows(rows)
if rows:
    plt.figure(figsize=(9, 4))
    plt.plot([r[0] for r in rows], [r[1] for r in rows], "o-")
    plt.xticks(rows and [r[0] for r in rows][::max(1, len(rows)//8)], rotation=45)
    plt.ylabel("median NDVI"); plt.tight_layout(); plt.savefig("ndvi.png", dpi=120)
    print("Wrote ndvi.csv and ndvi.png")
