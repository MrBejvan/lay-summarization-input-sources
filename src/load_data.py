from datasets import load_dataset
import random
import json
import os
from pathlib import Path

# constants
# used to calculate 90th percentile; applied to equation for context window size
P90 = 0.9
# used to estimate the cost for Calude API calls
TOKENS_PER_WORD = 1.5
# seed for repeatability
SEED = 42
# number of total papers sampled
N = 50


# helper functions
def stats(counts):
    counts = sorted(counts)
    return {
        "min": counts[0],
        "max": counts[-1],
        "avg": sum(counts)/len(counts),
        "p90": counts[int(P90 * len(counts))],
        "token_max_estimate": counts[-1] * TOKENS_PER_WORD,
        "token_avg_estimate": (sum(counts)/len(counts)) * TOKENS_PER_WORD
    }

# load in datasets
plos_dataset = load_dataset("BioLaySumm/BioLaySumm2025-PLOS")
elife_dataset = load_dataset("BioLaySumm/BioLaySumm2025-eLife")


# struct containing all data from plos and elife needed for experiment
records = []
# add plos to records
for i, paper in enumerate(plos_dataset["validation"]):
    records.append({
        "id": f"plos_{i}",
        "source": "plos",
        "dataset_split": "validation",
        "abstract": (paper["article"].split('\n', 1)[0]),
        "lay_summary": (paper["summary"]),
        "article": (paper["article"]),
    })

print("Number of PLOS articles: ", (len(records)))
# print(records[-1]["id"])


#### elife

# add elife to records
for i, paper in enumerate(elife_dataset["validation"]):
    records.append({
        "id": f"elife_{i}",
        "source": "elife",
        "dataset_split": "validation",
        "abstract": (paper["article"].split('\n', 1)[0]),
        "lay_summary": (paper["summary"]),
        "article": (paper["article"]),
    })

elife_list = [e for e in records if e["source"] == "elife"]
print("Number of eLife articles: ",(len(elife_list)))
# print(elife_list[-1]["id"])

for source in ["plos", "elife"]:
    for field in ["article", "abstract", "lay_summary"]:
        counts = [len(r[field].split()) for r in records if r["source"] == source]
        print(source, field, stats(counts))


### random sample selection
random.seed(SEED)
sample_set = []
for source in ["plos", "elife"]:
    pool = [r for r in records if r["source"] == source]
    selected_sample = random.sample(pool, N)
    sample_set.extend(selected_sample)

ids = [r["id"] for r in sample_set]
print(ids)
print(len(ids), len(set(ids)))

# define and set flag; used to manually check factuality
for r in sample_set:
    r["manual_check"] = False

manual_check_set = []
for source in ["plos", "elife"]:
    check_pool = [r for r in sample_set if r["source"] == source]
    check_sample = random.sample(check_pool, 5)
    manual_check_set.extend(check_sample)

check_ids = [r["id"] for r in manual_check_set]
print(check_ids)
print(len(check_ids), len(set(check_ids)))

for r in manual_check_set:
    r["manual_check"] = True

print(sum(r["manual_check"] for r in sample_set))

# output sample_set to json file to freeze the samples for future analysis
output_path = Path("data/sample.jsonl")
output_path.parent.mkdir(parents=True, exist_ok=True)
with output_path.open ("w", encoding="utf-8") as file:
    for r in sample_set:
        file.write(json.dumps(r) + "\n")