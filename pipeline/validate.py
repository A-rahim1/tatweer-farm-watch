import pandas as pd

lab = pd.read_csv("validation/label_sheet_edit.csv")
key = pd.read_csv("validation/answer_key.csv")[["id", "flag", "baseline", "recent"]]

order = {"bare": 0, "sparse-bare": 0.5, "sparse": 1, "green": 2}
lab["before"] = lab["label_before"].str.strip().map(order)
lab["after"] = lab["label_after"].str.strip().map(order)
lab["visible_loss"] = lab["after"] < lab["before"]

m = lab.merge(key, on="id")
print(len(m), "blocks")
print(pd.crosstab(m["flag"], m["visible_loss"], margins=True))
cols = ["n", "id", "lat", "lon", "label_before", "label_after",
        "visible_loss", "flag", "baseline", "recent"]
m[cols].to_csv("validation/validation_30.csv", index=False)