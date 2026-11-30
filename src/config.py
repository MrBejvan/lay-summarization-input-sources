from pathlib import Path


# constants
GEMMA_MODEL = "gemma3:4b"
CLAUDE_MODEL = "claude-sonnet-5-5"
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

# file paths
SAMPLE_PATH = "data/sample.jsonl"
PROMPT_PATH = "lay_prompt.txt"
PILOT_PATH = "data/pilot.jsonl"
TECH_PROMPT_PATH = "tech_prompt.txt"
CLAUDE_OUTPUT = "outputs/sample_claude.jsonl"
GEMMA_OUTPUT = "outputs/sample_gemma.jsonl"
SCORES = "outputs/scored_sample_run.jsonl"
BASELINE = "outputs/scored_baseline.jsonl"
FACT_PATH = Path("outputs/factuality.jsonl")


TARGET_WORDS = {
    "plos": 195,
    "elife": 390
}

TECH_TARGET_WORDS = {
    "plos": 270,
    "elife": 165
}