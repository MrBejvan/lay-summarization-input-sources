from config import SAMPLE_PATH, SCORES, FACT_PATH
from utils import read_jsonl
import nltk
import time
from pathlib import Path
import json
from summac.model_summac import SummaCZS
from collections import defaultdict

records = read_jsonl(SAMPLE_PATH)
scores = read_jsonl(SCORES)
refs = {r["id"]: r for r in records}

# paper order alternating plos and elife for balanced output in case of crash
plos_ids = [r["id"] for r in records if r["id"].startswith("plos")]
elife_ids = [r["id"] for r in records if r["id"].startswith("elife")]
order = [pid for pair in zip(plos_ids, elife_ids) for pid in pair]

#  lay summaries grouped by paper; tech summaries skipped and added 
lay_by_paper = defaultdict(list)
tech = []
for s in scores:
    if s["condition"] == "tech intermediate":
        tech.append(s)
    else:
        lay_by_paper[s["id"]].append(s)

queue = []
for pid in order:
    queue.append({"id": pid, "model": "human", "condition": "reference", "summary": refs[pid]["lay_summary"]})
    queue.extend(lay_by_paper[pid])

order_index = {pid: i for i, pid in enumerate(order)}
queue.extend(sorted(tech, key=lambda s: order_index[s["id"]]))


# factuality checks
out_dir = Path("outputs")
out_dir.mkdir(parents=True, exist_ok=True)

# checkpoint tracking in case of crash
done = set()
if FACT_PATH.exists():
    done = {(r["id"], r["model"], r["condition"]) for r in read_jsonl(FACT_PATH)}
to_do = [s for s in queue if (s["id"], s["model"], s["condition"]) not in done]
# queue count print; sanity check
print(f"queue: {len(queue)} | already done: {len(queue) - len(to_do)} | to score: {len(to_do)}")

# build summac model
model = SummaCZS(granularity="sentence", model_name="vitc", device="cuda", max_doc_sents=1000)

times = []
with open(FACT_PATH, "a", encoding="utf-8") as jf, \
    open(out_dir / "factuality.txt", "a", encoding="utf-8") as tf:
        for i, s in enumerate(to_do, start=1):
            start = time.time()
            source_text = refs[s["id"]]["article"]
            summary_text = s["summary"]
            try:
                result = model.score([source_text], [summary_text])
            except Exception as e:
                print(f"FAILED {s['id']} {s['model']} {s['condition']}: {e}")
                continue

            elapsed = time.time() - start
            times.append(elapsed)

            results_dict = {
                "id": s["id"],
                "model": s["model"],
                "condition": s["condition"],
                "summac": float(result["scores"][0]),
                "summary_sentence_count": len(nltk.sent_tokenize(s["summary"])),
                "article_sentence_count": len(nltk.sent_tokenize(source_text)),
                "time": elapsed

            }
            jf.write(json.dumps(results_dict) + "\n")
            jf.flush()
            tf.write(f"=== {s['id']}, {s['model']}, {s['condition']}, source_sent: {len(nltk.sent_tokenize(source_text))}, summary_sent: {len(nltk.sent_tokenize(summary_text))}, {results_dict['summac']} ===\n")
            tf.flush()

            avg_time = sum(times)/len(times)
            eta_hrs = avg_time * (len(to_do) - i) / 3600
            print(f"[{i}/{len(to_do)}] {s['id']} {s['model']} {s['condition']} "
                  f"{results_dict['summac']:.4f} {elapsed:.0f} | ETA {eta_hrs:.1f} h")
            

