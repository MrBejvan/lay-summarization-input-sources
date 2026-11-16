from datasets import load_dataset

plos_dataset = load_dataset("BioLaySumm/BioLaySumm2025-PLOS")

elife_dataset = load_dataset("BioLaySumm/BioLaySumm2025-eLife")


print("PLOS dataset: ", plos_dataset)

print("PLOS Validation Article Sample")
print(plos_dataset["validation"][0]["article"][:500])

print("PLOS Validation Summary Sample")
print(plos_dataset["validation"][0]["summary"][:200])

print("PLOS section headings")
print(plos_dataset["validation"][0]["section_headings"])

records = []

for i, paper in enumerate(plos_dataset["validation"]):
    records.append({
        "id": f"plos_{i}",
        "source": "plos",
        "dataset_split": "validation",
        "abstract": (paper["article"].split('\n', 1)[0]),
        "lay_summary": (paper["summary"]),
        "article": (paper["article"]),
    })

print(len(records))
print(records[-1]["id"])

plos_counts = [len(r["abstract"].split()) for r in records if r["source"] == "plos"]
plos_abstract_max_words = max(plos_counts)
plos_abstract_min_words = min(plos_counts)

plos_total = 0
for i in plos_counts:
    plos_total += i

plos_avg = plos_total/ len(records)
print(plos_abstract_max_words, plos_abstract_min_words, plos_avg)

####

print("eLife dataset: ", elife_dataset)

print("eLife Validation Article Sample")
print(elife_dataset["validation"][0]["article"][:500])

print("eLife Validation Summary Sample")
print(elife_dataset["validation"][0]["summary"][:200])

print("eLife section headings")
print(elife_dataset["validation"][0]["section_headings"])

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
print(len(elife_list))
print(elife_list[-1]["id"])

elife_counts = [len(r["abstract"].split()) for r in records if r["source"] == "elife"]
elife_abstract_max_words = max(elife_counts)
elife_abstract_min_words = min(elife_counts)

elife_total = 0
for i in elife_counts:
    elife_total += i

elife_avg = elife_total/ len(elife_list)

print(elife_abstract_max_words, elife_abstract_min_words, elife_avg)