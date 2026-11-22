import json
from config import P90, TOKENS_PER_WORD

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

def read_jsonl(path):
    read_list = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            read_list.append(json.loads(line))
    return read_list