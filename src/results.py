from utils import read_jsonl
import pandas as pd
from config import SCORES, BASELINE

records = read_jsonl(SCORES)

df = pd.DataFrame(records)

lay_filter = df[df["condition"] != "tech intermediate"]

table1 = lay_filter.groupby(["model", "condition", "source"])[["rouge1", "rouge2", "rougeL", "FKGL", "CLI", "DCRS", "word_count"]].agg(["mean", "std"])
print("lay summary scores: ", table1)

# Baseline; scores from human written lay summaries
records = read_jsonl(BASELINE)

df = pd.DataFrame(records)

table2 = df.groupby("source")[["FKGL", "CLI", "DCRS"]].agg(["mean", "std"])
print("baseline: ", table2)

with open("combined_tables.csv", "w", newline='') as file:
    table1.to_csv(file, index=False)
    file.write('\n')
    table2.to_csv(file, index=False)