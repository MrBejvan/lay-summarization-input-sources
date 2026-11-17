from config import TARGET_WORDS, SAMPLE_PATH, PROMPT_PATH
from utils import read_jsonl
import ollama

records = read_jsonl(SAMPLE_PATH)
print(len(records), records[0]["id"], records[0]["manual_check"])

with open(PROMPT_PATH, "r", encoding="utf-8") as file:
    template  = file.read()

# Gemma abstract only input
r = records[0]
prompt = template.format(
    input_text = r["abstract"],
    target_words = TARGET_WORDS[r["source"]]
)

print(prompt)

### Gemma call
response = ollama.chat(
    model="gemma3:4b",
    messages=[{"role": "user", "content": prompt}],
    options={"num_ctx": 8192, "temperature": 0},
)

print(response.message.content)
print(len(response.message.content.split()))
print(response.prompt_eval_count)
print(response.eval_count)


# Gemma full article input
r = records[0]
prompt = template.format(
    input_text = r["article"],
    target_words = TARGET_WORDS[r["source"]]
)

print(prompt)

### Gemma call
response = ollama.chat(
    model="gemma3:4b",
    messages=[{"role": "user", "content": prompt}],
    options={"num_ctx": 32768, "temperature": 0},
)

print(response.message.content)
print(len(response.message.content.split()))
print(response.prompt_eval_count)
print(response.eval_count)
