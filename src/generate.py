from config import TARGET_WORDS, SAMPLE_PATH, PROMPT_PATH, PILOT_PATH, GEMMA_MODEL, TECH_TARGET_WORDS, TECH_PROMPT_PATH
from utils import read_jsonl
import ollama
import json
from pathlib import Path



# start with PILOT_PATH then switch to SAMPLE_PATH
records = read_jsonl(PILOT_PATH)
print(len(records))

with open(TECH_PROMPT_PATH, "r", encoding="utf-8") as file:
    tech_template  = file.read()

with open(PROMPT_PATH, "r", encoding="utf-8") as file:
    template  = file.read()

# setup file for outputs to be recorded
out_dir = Path("outputs")
out_dir.mkdir(parents=True, exist_ok=True)
with open(out_dir / "pilot_gemma.jsonl", "a", encoding="utf-8") as jf, \
    open(out_dir / "pilot_gemma.txt", "a", encoding="utf-8") as tf:
    for r in records:
        # absract-only method
        # define the prompt
        prompt = template.format(
            input_text = r["abstract"],
            target_words = TARGET_WORDS[r["source"]]
        )
        
        ### Gemma call; capture in response
        response = ollama.chat(
            model=GEMMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            options={"num_ctx": 8192, "temperature": 0},
        )

        summary = response.message.content
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": GEMMA_MODEL,
                  "condition": "abstract-only",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.prompt_eval_count,
                  "output_tokens": response.eval_count,
                  "num_ctx": 8192
                  }
        
        # truncation warning
        if response.prompt_eval_count >= record["num_ctx"] - 500:
            print(f"WARNING: possilbe trunctation on {record["id"]} ({record["condition"]}): "
                  f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")

    # full article method
    for r in records:
        prompt = template.format(
            input_text = r["article"],
            target_words = TARGET_WORDS[r["source"]]
        )

        ### Gemma call; capture in response
        response = ollama.chat(
            model=GEMMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            options={"num_ctx": 32768, "temperature": 0},
        )
        summary = response.message.content
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": GEMMA_MODEL,
                  "condition": "full article",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.prompt_eval_count,
                  "output_tokens": response.eval_count,
                  "num_ctx": 32768
                  }

        # truncation warning
        if response.prompt_eval_count >= record["num_ctx"] - 500:
            print(f"WARNING: possilbe trunctation on {record["id"]} ({record["condition"]}): "
                  f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")


    # intermediate generated abstract method
    # generate technical summary and write
    for r in records:
        tech_prompt = tech_template.format(
            input_text = r["article"],
            tech_target_words = TECH_TARGET_WORDS[r["source"]]
        )

        ### Gemma call; capture in response
        response = ollama.chat(
            model=GEMMA_MODEL,
            messages=[{"role": "user", "content": tech_prompt}],
            options={"num_ctx": 32768, "temperature": 0},
        )
        summary = response.message.content
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": GEMMA_MODEL,
                  "condition": "tech intermediate",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.prompt_eval_count,
                  "output_tokens": response.eval_count,
                  "num_ctx": 32768
                  }

        # truncation warning
        if response.prompt_eval_count >= record["num_ctx"] - 500:
            print(f"WARNING: possilbe trunctation on {record["id"]} ({record["condition"]}): "
                  f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")

        # abstract-method using intermediate generated abstract 
        prompt = template.format(
            input_text = record["summary"],
            target_words = TARGET_WORDS[r["source"]]
        )
        
        ### Gemma call; capture in response
        response = ollama.chat(
            model=GEMMA_MODEL,
            messages=[{"role": "user", "content": prompt}],
            options={"num_ctx": 8192, "temperature": 0},
        )

        summary = response.message.content
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": GEMMA_MODEL,
                  "condition": "from generated summary",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.prompt_eval_count,
                  "output_tokens": response.eval_count,
                  "num_ctx": 8192
                  }
        
        # truncation warning
        if response.prompt_eval_count >= record["num_ctx"] - 500:
            print(f"WARNING: possilbe trunctation on {record["id"]} ({record["condition"]}): "
                  f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")