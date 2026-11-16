from datasets import load_dataset

# used to calculate 90th percentile; applied to equation for context window size
P90 = 0.9
# used to estimate the cost for Calude API calls
TOKENS_PER_WORD = 1.5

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

#### plos
# print("PLOS dataset: ", plos_dataset)

# print("PLOS Validation Article Sample")
# print(plos_dataset["validation"][0]["article"][:500])

# print("PLOS Validation Summary Sample")
# print(plos_dataset["validation"][0]["summary"][:200])

# print("PLOS section headings")
# print(plos_dataset["validation"][0]["section_headings"])

# create struct containing all data from plos and elife needed for experiment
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

# print("eLife dataset: ", elife_dataset)

# print("eLife Validation Article Sample")
# print(elife_dataset["validation"][0]["article"][:500])

# print("eLife Validation Summary Sample")
# print(elife_dataset["validation"][0]["summary"][:200])

# print("eLife section headings")
# print(elife_dataset["validation"][0]["section_headings"])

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

