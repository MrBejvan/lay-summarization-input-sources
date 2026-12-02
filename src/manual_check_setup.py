import random
from pathlib import Path
from config import SAMPLE_PATH, SCORES, FACT_PATH, CLAUDE_MODEL, GEMMA_MODEL
from utils import read_jsonl
import pandas as pd

records = read_jsonl(SAMPLE_PATH)
scores = read_jsonl(SCORES)
facts = read_jsonl(FACT_PATH)

refs = {r["id"]: r for r in records}
check_ids = [r["id"] for r in records if r["manual_check"]]
print(len(check_ids), check_ids)

# lay summaries and generated technical abstracts for manual check articles
lay = {}
tech = {}

for s in scores:
    if s["id"] in check_ids:
        if s["condition"] == "from generated summary":
            lay[(s["id"], s["model"])] = s["summary"]
        if s["condition"] == "tech intermediate":
            tech[(s["id"], s["model"])] = s["summary"]

# summac for the same conditions
summac = {}
for f in facts:
    if f["condition"] == "from generated summary":
        summac[(f["id"], f["model"])] = f["summac"]

output = Path("manual_check")
(output / "articles").mkdir(parents=True, exist_ok=True)

random.seed(42)
with open(output / "papers.md", "w", encoding="utf-8") as md, \
     open(output / "score_card.csv", "w", encoding="utf-8") as score_card, \
     open(output / "key.csv", "w", encoding="utf-8") as key:

    # scoring sheet for manual checks
    score_card.write("paper,summary,verdict,error_types,error_source,example\n")
    # key to match after blind checks are complete
    key.write("paper,summary,model,summac\n")

    # blindfold
    for pid in check_ids:
        if random.random() < 0.5:
            a_model, b_model = CLAUDE_MODEL, GEMMA_MODEL
        else:
            a_model, b_model = GEMMA_MODEL, CLAUDE_MODEL
    
        # organize and write out text for evaluation
        with open(output / "articles" / f"{pid}.txt", "w", encoding="utf-8") as article:
            article.write(refs[pid]["article"])

            md.write(f"# {pid}\n\n ## Abstract\n\n{refs[pid]["abstract"]}\n\n")

            for label, model in [("A", a_model), ("B", b_model)]:
                md.write(f"## Summary {label}\n\n{lay[(pid, model)]}\n\n")
                md.write(f"## Intermediate {label} (only if you find an error)\n\n{tech[(pid, model)]}\n\n")
                score_card.write(f"{pid},{label},,,,\n")
                key.write(f"{pid},{label},{model},{summac[(pid, model)]:.4f}\n")

            md.write("---\n\n")



# Unblind the papers
score_card = pd.read_csv("manual_check/score_card.csv")
key = pd.read_csv("manual_check/key.csv")

df = score_card.merge(key, on=["paper", "summary"])
df = df[df["verdict"] != "skip (time constraint)"]

df["summac_verdict"] = (df["summac"] > df["summac"].median()).map({True: "high", False: "low"})
df["manual_bin"] = df["verdict"].str.contains("clean").map({True: "clean", False: "error"})

detail = df[["paper", "summary", "model", "summac", "verdict", "error_types", "error_source"]].sort_values("summac")
crosstable_full = (pd.crosstab(df["summac_verdict"], df["manual_verdict"]))
crosstable_bin = (pd.crosstab(df["summac_verdict"], df["manual_bin"]))

with open("outputs/manual_check_results.csv", "w", newline="") as file:
    detail.to_csv(file, index=False)
    file.write("\n")
    crosstable_full.to_csv(file)
    file.write("\n")
    crosstable_bin.to_csv(file)

print(df[["paper", "summary", "model", "summac", "verdict", "manual_verdict"]].sort_values("summac"))
print(crosstable_full)
print(crosstable_bin)