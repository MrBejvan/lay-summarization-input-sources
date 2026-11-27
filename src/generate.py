from config import TARGET_WORDS, SAMPLE_PATH, PROMPT_PATH, PILOT_PATH, GEMMA_MODEL, TECH_TARGET_WORDS, TECH_PROMPT_PATH, CLAUDE_MODEL
from utils import read_jsonl
import ollama
import json
from pathlib import Path
from anthropic import Anthropic
from dotenv import load_dotenv
import os


# start with PILOT_PATH then switch to SAMPLE_PATH
records = read_jsonl(SAMPLE_PATH)
print(len(records))

with open(TECH_PROMPT_PATH, "r", encoding="utf-8") as file:
    tech_template  = file.read()

with open(PROMPT_PATH, "r", encoding="utf-8") as file:
    template  = file.read()

# setup file for outputs to be recorded
# out_dir = Path("outputs")
# out_dir.mkdir(parents=True, exist_ok=True)
# with open(out_dir / "sample_gemma.jsonl", "a", encoding="utf-8") as jf, \
#     open(out_dir / "sample_gemma.txt", "a", encoding="utf-8") as tf:
#     for r in records:
#         # absract-only method
#         # define the prompt
#         prompt = template.format(
#             input_text = r["abstract"],
#             target_words = TARGET_WORDS[r["source"]]
#         )
        
#         ### Gemma call; capture in response
#         response = ollama.chat(
#             model=GEMMA_MODEL,
#             messages=[{"role": "user", "content": prompt}],
#             options={"num_ctx": 8192, "temperature": 0},
#         )

#         summary = response.message.content
#         # output
#         record = {"id": r["id"],
#                   "source": r["source"],
#                   "model": GEMMA_MODEL,
#                   "condition": "abstract-only",
#                   "summary": summary,
#                   "word_count": len(summary.split()),
#                   "prompt_tokens": response.prompt_eval_count,
#                   "output_tokens": response.eval_count,
#                   "num_ctx": 8192
#                   }
        
#         # truncation warning
#         if response.prompt_eval_count >= record["num_ctx"] - 500:
#             print(f"WARNING: possilbe truncation on {record["id"]} ({record["condition"]}): "
#                   f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
#         jf.write(json.dumps(record) + "\n")
#         tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")

#     # full article method
#     for r in records:
#         prompt = template.format(
#             input_text = r["article"],
#             target_words = TARGET_WORDS[r["source"]]
#         )

#         ### Gemma call; capture in response
#         response = ollama.chat(
#             model=GEMMA_MODEL,
#             messages=[{"role": "user", "content": prompt}],
#             options={"num_ctx": 32768, "temperature": 0},
#         )
#         summary = response.message.content
#         # output
#         record = {"id": r["id"],
#                   "source": r["source"],
#                   "model": GEMMA_MODEL,
#                   "condition": "full article",
#                   "summary": summary,
#                   "word_count": len(summary.split()),
#                   "prompt_tokens": response.prompt_eval_count,
#                   "output_tokens": response.eval_count,
#                   "num_ctx": 32768
#                   }

#         # truncation warning
#         if response.prompt_eval_count >= record["num_ctx"] - 500:
#             print(f"WARNING: possilbe truncation on {record["id"]} ({record["condition"]}): "
#                   f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
#         jf.write(json.dumps(record) + "\n")
#         tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")


#     # intermediate generated abstract method
#     # generate technical summary and write
#     for r in records:
#         tech_prompt = tech_template.format(
#             input_text = r["article"],
#             tech_target_words = TECH_TARGET_WORDS[r["source"]]
#         )

#         ### Gemma call; capture in response
#         response = ollama.chat(
#             model=GEMMA_MODEL,
#             messages=[{"role": "user", "content": tech_prompt}],
#             options={"num_ctx": 32768, "temperature": 0},
#         )
#         summary = response.message.content
#         # output
#         record = {"id": r["id"],
#                   "source": r["source"],
#                   "model": GEMMA_MODEL,
#                   "condition": "tech intermediate",
#                   "summary": summary,
#                   "word_count": len(summary.split()),
#                   "prompt_tokens": response.prompt_eval_count,
#                   "output_tokens": response.eval_count,
#                   "num_ctx": 32768
#                   }

#         # truncation warning
#         if response.prompt_eval_count >= record["num_ctx"] - 500:
#             print(f"WARNING: possilbe truncation on {record["id"]} ({record["condition"]}): "
#                   f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
#         jf.write(json.dumps(record) + "\n")
#         tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")

#         # abstract-method using intermediate generated abstract 
#         prompt = template.format(
#             input_text = record["summary"],
#             target_words = TARGET_WORDS[r["source"]]
#         )
        
#         ### Gemma call; capture in response
#         response = ollama.chat(
#             model=GEMMA_MODEL,
#             messages=[{"role": "user", "content": prompt}],
#             options={"num_ctx": 8192, "temperature": 0},
#         )

#         summary = response.message.content
#         # output
#         record = {"id": r["id"],
#                   "source": r["source"],
#                   "model": GEMMA_MODEL,
#                   "condition": "from generated summary",
#                   "summary": summary,
#                   "word_count": len(summary.split()),
#                   "prompt_tokens": response.prompt_eval_count,
#                   "output_tokens": response.eval_count,
#                   "num_ctx": 8192
#                   }
        
#         # truncation warning
#         if response.prompt_eval_count >= record["num_ctx"] - 500:
#             print(f"WARNING: possilbe truncation on {record["id"]} ({record["condition"]}): "
#                   f"{response.prompt_eval_count} tokens read, num_ctx = {record["num_ctx"]}")
            
#         jf.write(json.dumps(record) + "\n")
#         tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")

# Claude api call

load_dotenv(override=True)
client = Anthropic()

out_dir = Path("outputs")
out_dir.mkdir(parents=True, exist_ok=True)
with open(out_dir / "sample_claude.jsonl", "a", encoding="utf-8") as jf, \
    open(out_dir / "sample_claude.txt", "a", encoding="utf-8") as tf:
    for r in records:

        # abstract-only method
        prompt = template.format(
            input_text = r["abstract"],
            target_words = TARGET_WORDS[r["source"]]
        )

        response = client.messages.create(
            max_tokens= 4096,
            messages=[{"role": "user", "content": prompt}],
            model=CLAUDE_MODEL
        )

        summary = "".join(b.text for b in response.content if b.type == "text")
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": CLAUDE_MODEL,
                  "condition": "abstract-only",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.usage.input_tokens,
                  "output_tokens": response.usage.output_tokens,
                  "max_tokens": 4096
                  }
        
        # truncation warning
        if response.stop_reason == "max_tokens":
            print(f"WARNING: truncation on {record["id"]} ({record["condition"]}): "
                  f"{response.usage.output_tokens} output tokens , max_tokens = {record["max_tokens"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")

    # full article method
    for r in records:
        prompt = template.format(
            input_text = r["article"],
            target_words = TARGET_WORDS[r["source"]]
        )

        ### Claude call; capture in response
        response = client.messages.create(
            max_tokens= 4096,
            messages=[{"role": "user", "content": prompt}],
            model=CLAUDE_MODEL
        )

        summary = "".join(b.text for b in response.content if b.type == "text")
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": CLAUDE_MODEL,
                  "condition": "full article",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.usage.input_tokens,
                  "output_tokens": response.usage.output_tokens,
                  "max_tokens": 4096
                  }

        # truncation warning
        if response.stop_reason == "max_tokens":
            print(f"WARNING: truncation on {record["id"]} ({record["condition"]}): "
                  f"{response.usage.output_tokens} output tokens , max_tokens = {record["max_tokens"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")


    # intermediate generated abstract method
    # generate technical summary and write
    for r in records:
        tech_prompt = tech_template.format(
            input_text = r["article"],
            tech_target_words = TECH_TARGET_WORDS[r["source"]]
        )

        ### Claude call; capture in response
        response = client.messages.create(
            max_tokens= 4096,
            messages=[{"role": "user", "content": tech_prompt}],
            model=CLAUDE_MODEL
        )

        summary = "".join(b.text for b in response.content if b.type == "text")
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": CLAUDE_MODEL,
                  "condition": "tech intermediate",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.usage.input_tokens,
                  "output_tokens": response.usage.output_tokens,
                  "max_tokens": 4096
                  }

        # truncation warning
        if response.stop_reason == "max_tokens":
            print(f"WARNING: truncation on {record["id"]} ({record["condition"]}): "
                  f"{response.usage.output_tokens} output tokens , max_tokens = {record["max_tokens"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")

        # abstract-method using intermediate generated abstract 
        prompt = template.format(
            input_text = record["summary"],
            target_words = TARGET_WORDS[r["source"]]
        )
        
        ### Claude call; capture in response
        response = client.messages.create(
            max_tokens= 4096,
            messages=[{"role": "user", "content": prompt}],
            model=CLAUDE_MODEL
        )

        summary = "".join(b.text for b in response.content if b.type == "text")
        # output
        record = {"id": r["id"],
                  "source": r["source"],
                  "model": CLAUDE_MODEL,
                  "condition": "from generated summary",
                  "summary": summary,
                  "word_count": len(summary.split()),
                  "prompt_tokens": response.usage.input_tokens,
                  "output_tokens": response.usage.output_tokens,
                  "max_tokens": 4096
                  }
        
        # truncation warning
        if response.stop_reason == "max_tokens":
            print(f"WARNING: truncation on {record["id"]} ({record["condition"]}): "
                  f"{response.usage.output_tokens} output tokens , max_tokens = {record["max_tokens"]}")
            
        jf.write(json.dumps(record) + "\n")
        tf.write(f"=== {record["id"]} | {record["condition"]} | {record["word_count"]} | {record["prompt_tokens"]} ===\n{summary}\n\n")
