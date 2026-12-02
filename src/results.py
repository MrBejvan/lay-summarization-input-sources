from utils import read_jsonl
import pandas as pd
from config import SCORES, BASELINE, FACT_PATH

records = read_jsonl(SCORES)
fact_records = read_jsonl(FACT_PATH)

df = pd.DataFrame(records)
fact_df = pd.DataFrame(fact_records)

fact_df["source"] = fact_df["id"].str.split("_").str[0]

lay_filter = df[df["condition"] != "tech intermediate"]

table1 = lay_filter.groupby(["model", "condition", "source"])[["rouge1", "rouge2", "rougeL", "FKGL", "CLI", "DCRS", "word_count"]].agg(["mean", "std"])
print("lay summary scores: ", table1)

# Baseline; scores from human written lay summaries
records = read_jsonl(BASELINE)

df = pd.DataFrame(records)

table2 = df.groupby("source")[["FKGL", "CLI", "DCRS"]].agg(["mean", "std"])
print("baseline: ", table2)

with open("outputs/ROUGE_and_readability_tables.csv", "w", newline='') as file:
    table1.to_csv(file)
    file.write('\n')
    table2.to_csv(file)

fact_table = fact_df.groupby(["model", "condition", "source"])["summac"].agg(["mean", "std"])
print(fact_table)
fact_table.to_csv("outputs/summac.csv")