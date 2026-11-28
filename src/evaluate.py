from config import CLAUDE_OUTPUT, GEMMA_OUTPUT, SAMPLE_PATH, CLAUDE_MODEL, GEMMA_MODEL
from utils import read_jsonl
import json
from rouge_score import rouge_scorer
import re
import textstat
import pandas as pd
from pathlib import Path


# lay summary outputs = ROUGE and readability (FKGL + textstat)

# load and join all  outputs + strip any preambles
records = read_jsonl(SAMPLE_PATH)
refs = {r["id"]: r for r in records}

claude_output = read_jsonl(CLAUDE_OUTPUT)
gemma_output = read_jsonl(GEMMA_OUTPUT)
records = claude_output + gemma_output

# ROUGE scoring mech.
scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)

claude_stripped_count = 0
gemma_stripped_count = 0

# strip any preambles; recount word_count
for r in records:
    # sanity check
    first_sent = re.split(r"\.\s+", r["summary"], maxsplit=1)[0]

    if r["summary"].startswith("Here") and "summary" in first_sent:
        r["summary"] = re.split(r"\.\s+", r["summary"], maxsplit=1)[1].strip()
        r["word_count"] = len(r["summary"].split())
        if r["model"] == GEMMA_MODEL:
            gemma_stripped_count += 1
        if r["model"] == CLAUDE_MODEL:
            claude_stripped_count += 1
                
print(f"Claude: {claude_stripped_count}")
print(f"Gemma: {gemma_stripped_count}")

# Metrics
out_dir = Path("outputs")
out_dir.mkdir(parents=True, exist_ok=True)
with open(out_dir / "scored_sample_run.jsonl", "w", encoding="utf-8") as jf, \
    open(out_dir / "scored_sample_run.txt", "w", encoding="utf-8") as tf:
        for r in records:
            if r["condition"] != "tech intermediate":
                match = refs.get(r["id"])
                
                # ROUGE analysis
                scores = scorer.score(match["lay_summary"], r["summary"])
                r["rouge1"] = scores["rouge1"].fmeasure
                r["rouge2"] = scores["rouge2"].fmeasure
                r["rougeL"] = scores["rougeL"].fmeasure

                # readability; lower = easier to read
                r["FKGL"] = textstat.flesch_kincaid_grade(r["summary"])
                r["CLI"] = textstat.coleman_liau_index(r["summary"])
                r["DCRS"] = textstat.dale_chall_readability_score(r["summary"])
                
                tf.write(f"=== {r["id"]} | {r["source"]} | {r["condition"]} | {r["rouge1"]:.3f} | {r["rouge2"]:.3f} | {r["rougeL"]:.3f} | {r["FKGL"]:.3f} | {r["CLI"]:.3f} | {r["DCRS"]:.3f} ===\n")
            # capture all conditions (tech int)
            jf.write(json.dumps(r) + "\n")


with open(out_dir / "scored_baseline.jsonl", "w", encoding="utf-8") as jf, \
    open(out_dir / "scored_baseline.txt", "w", encoding="utf-8") as tf:
        for r in refs.values():
            # readability baseline using human written lay summaries
            # readability; lower = easier to read
            r["FKGL"] = textstat.flesch_kincaid_grade(r["lay_summary"])
            r["CLI"] = textstat.coleman_liau_index(r["lay_summary"])
            r["DCRS"] = textstat.dale_chall_readability_score(r["lay_summary"])

            jf.write(json.dumps({"id": r["id"],
                                 "source": r["source"],
                                 "FKGL": r["FKGL"],
                                 "CLI": r["CLI"],
                                 "DCRS": r["DCRS"]
                                 }) + "\n")
            tf.write(f"=== {r["id"]} | {r["source"]} | {r["FKGL"]:.3f} | {r["CLI"]:.3f} | {r["DCRS"]:.3f} ===\n")


# sanity check
print(records[0]["rouge1"], records[0]["rouge2"], records[0]["rougeL"])
ref = refs["plos_1309"]
print(ref["FKGL"], ref["CLI"], ref["DCRS"])
