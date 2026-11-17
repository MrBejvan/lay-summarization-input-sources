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

