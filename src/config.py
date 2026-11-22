# constants
# used to calculate 90th percentile; applied to equation for context window size
P90 = 0.9
# used to estimate the cost for Calude API calls
TOKENS_PER_WORD = 1.5
# seed for repeatability
SEED = 42
# seed for pilot sample
PILOT_SEED = 33
# number of total papers sampled
N = 50

SAMPLE_PATH = "data/sample.jsonl"
PROMPT_PATH = "prompts.txt"
PILOT_PATH = "data/pilot.jsonl"

TARGET_WORDS = {
    "plos": 195,
    "elife": 390
}

PILOT_TARGET_WORDS = {
    "plos": 270,
    "elife": 165
}