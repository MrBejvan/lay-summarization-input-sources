import pandas as pd


# Unblind the papers
score_card = pd.read_csv("manual_check/score_card.csv")
key = pd.read_csv("manual_check/key.csv")

df = score_card.merge(key, on=["paper", "summary"])
df = df[df["verdict"] != "skip (time constraint)"]

df["summac_verdict"] = (df["summac"] > df["summac"].median()).map({True: "high", False: "low"})
df["manual_bin"] = df["verdict"].str.contains("clean").map({True: "clean", False: "error"})

detail = df[["paper", "summary", "model", "summac", "verdict", "error_types", "error_source"]].sort_values("summac")
crosstable_full = (pd.crosstab(df["summac_verdict"], df["verdict"]))
crosstable_bin = (pd.crosstab(df["summac_verdict"], df["manual_bin"]))

with open("outputs/manual_check_results.csv", "w", newline="") as file:
    detail.to_csv(file, index=False)
    file.write("\n")
    crosstable_full.to_csv(file)
    file.write("\n")
    crosstable_bin.to_csv(file)

print(df[["paper", "summary", "model", "summac", "verdict", "verdict"]].sort_values("summac"))
print(crosstable_full)
print(crosstable_bin)