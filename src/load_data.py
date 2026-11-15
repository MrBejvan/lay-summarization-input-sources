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


print("eLife dataset: ", elife_dataset)

print("eLife Validation Article Sample")
print(elife_dataset["validation"][0]["article"][:500])

print("eLife Validation Summary Sample")
print(elife_dataset["validation"][0]["summary"][:200])

print("eLife section headings")
print(elife_dataset["validation"][0]["section_headings"])