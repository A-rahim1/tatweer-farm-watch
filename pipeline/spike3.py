"""Find where the 2022/2023 step change in NDVI comes from.
Usage: python pipeline/spike3.py LAT LON
Prints, per scene, the processing baseline, the offset the metadata declares,
raw band values, and NDVI computed two ways. Untested draft."""
import sys
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
from pystac_client import Client

lat, lon = float(sys.argv[1]), float(sys.argv[2])
half = 0.0005
bbox = [lon - half, lat - half, lon + half, lat + half]

client = Client.open("https://earth-search.aws.element84.com/v1")
items = sorted(client.search(collections=["sentinel-2-l2a"], bbox=bbox,
                             datetime="2021-10-01/2023-03-31",
                             query={"eo:cloud_cover": {"lt": 30}},
                             max_items=200).items(), key=lambda i: i.datetime)
items = items[::2]
print(f"{len(items)} scenes")

def read(href, shape=None):
    with rasterio.open(href) as src:
        b = transform_bounds("EPSG:4326", src.crs, *bbox)
        win = from_bounds(*b, transform=src.transform)
        kw = {"out_shape": shape, "resampling": Resampling.nearest} if shape else {}
        return src.read(1, window=win, **kw).astype("float32")

print("date        baseline  meta_offset  red_DN  nir_DN  ndvi_no_offset  ndvi_minus0.1")
for it in items:
    try:
        red = read(it.assets["red"].href)
        nir = read(it.assets["nir"].href)
        scl = read(it.assets["scl"].href, shape=red.shape)
        valid = np.isin(scl, [4, 5])
        if valid.sum() < 5:
            continue
        r, n = float(np.median(red[valid])), float(np.median(nir[valid]))
        rb = (it.assets["red"].extra_fields.get("raster:bands") or [{}])[0]
        r2, n2 = max(r * 1e-4 - 0.1, 1e-4), max(n * 1e-4 - 0.1, 1e-4)
        print(it.datetime.date(), "  ", it.properties.get("s2:processing_baseline"),
              "  ", rb.get("offset"), "  ", int(r), "  ", int(n), "  ",
              round((n - r) / (n + r), 3), "  ", round((n2 - r2) / (n2 + r2), 3))
    except Exception as e:
        print("skip", it.id, type(e).__name__, e)
