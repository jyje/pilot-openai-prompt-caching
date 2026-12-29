import argparse
import json
import os
from importlib import import_module
from time import perf_counter
from uuid import uuid4

CASES = ["case01_ownership", "case02_routing", "case03_retention", "case04_quota"]
MODEL = "gpt-6-luna"


def prompts(case):
    field, pattern, variant = sample(case)
    groups = {
        "fixed": ["fixed"],
        "variable": ["first", "last"],
        "short": ["short", "long"],
        "edit": ["before", "after"],
    }[variant]
    for group in groups:
        count = 12 if group == "short" else 250
        values = [pattern.format(j % 11 + 1) for j in range(count)]
        if group == "after":
            values[125] = "32 GPUs"
        catalog = "".join(f"service-{j:03d} {field} = {value}\n" for j, value in enumerate(values))
        for i in [125, 126, 127] if variant == "edit" else [2, 5, 8]:
            question = f"Return only the {field} for service-{i:03d}."
            yield (
                group,
                question + "\n" + catalog if group == "first" else catalog + "\n" + question,
                values[i],
            )


def preview(case):
    return [(g, len(p), p[:45], p[-60:]) for g, p, _ in prompts(case)]


def request_payload(case, group, prompt, cache_key):
    if group == "first":
        question, catalog = prompt.split("\n", 1)
    else:
        catalog, question = prompt.rsplit("\n\n", 1)
    prefix = catalog.splitlines(keepends=True)
    segments = ["".join(prefix[:125]), "".join(prefix[125:])] if case == 4 else [catalog]
    content = [
        {"type": "input_text", "text": segment, "prompt_cache_breakpoint": {"mode": "explicit"}}
        for segment in segments
    ]
    question_block = {"type": "input_text", "text": question}
    if group == "first":
        content.insert(0, question_block)
    else:
        content.append(question_block)
    return {
        "model": MODEL,
        "input": [{"role": "user", "content": content}],
        "reasoning": {"effort": "low", "summary": "auto"},
        "prompt_cache_key": cache_key,
        "prompt_cache_options": {"mode": "explicit"},
        "max_output_tokens": 512,
        "store": False,
    }


def execute(case, client, mode, batch_id):
    if mode not in ("offline", "live"):
        raise ValueError("Use live or offline")
    rows = []
    cache_key = f"pilot-{uuid4().hex}"
    for group, prompt, expected in prompts(case):
        row = {"group": group, "expected": expected, "answer": expected}
        if client:
            start = perf_counter()
            response = client.responses.create(**request_payload(case, group, prompt, cache_key))
            u = response.usage
            row.update(
                answer=response.output_text,
                seconds=round(perf_counter() - start, 4),
                **usage(
                    u.input_tokens,
                    u.input_tokens_details.cached_tokens,
                    u.output_tokens,
                    writes=getattr(u.input_tokens_details, "cache_write_tokens", 0) or 0,
                ),
            )
        rows.append(row)
    return {"rows": rows}


def sample(case):
    return import_module(CASES[case - 1] + ".sample").DATA


def usage(tokens, cached=0, output=0, batch=False, writes=0):
    # USD per million tokens, standard rates. Batch text jobs use a 50% discount.
    price = (
        tokens * 0.02
        if MODEL.startswith("text-embedding")
        else (tokens - cached - writes) * 0.10 + cached * 0.01 + writes * 0.125 + output * 0.50
    )
    return {
        "cache_write_tokens": writes,
        "input_tokens": tokens,
        "cached_tokens": cached,
        "output_tokens": output,
        "estimated_usd": round(price * (0.5 if batch else 1) / 1e6, 10),
    }


def run(case, mode="offline", batch_id=""):
    client = None
    if mode != "offline":
        key = os.getenv("OPENAI_API_KEY", "").strip()
        if not key or key == "DUMMY_REPLACE_ME":
            raise ValueError("Replace the placeholder OPENAI_API_KEY before a live run")
        from openai import OpenAI

        client = OpenAI(max_retries=0, timeout=60)
    return dict(case=case, model=MODEL, mode=mode, **execute(case, client, mode, batch_id))


def summarize(result):
    rows = result.get("rows", [])
    if result["mode"] == "offline":
        print("모의 결과 · API 비용 없음")
    measured = [r for r in rows if "estimated_usd" in r]
    if measured:
        print(
            f"Estimated USD (reported usage only): {sum(r['estimated_usd'] for r in measured):.10f}"
        )
    for group in sorted({r["group"] for r in rows if "group" in r}):
        subset = [r for r in rows if r.get("group") == group]
        tokens = sum(r.get("input_tokens", 0) for r in subset)
        if tokens:
            print(
                group,
                "cached share",
                format(sum(r["cached_tokens"] for r in subset) / tokens, ".1%"),
            )
    if rows and "correct" in rows[0]:
        print("Top-1", sum(r["correct"] for r in rows), "/", len(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case", type=int, choices=range(1, 5))
    parser.add_argument(
        "--mode", choices=["offline", "live", "submit", "collect"], default="offline"
    )
    parser.add_argument("--batch-id", default="")
    args = parser.parse_args()
    data = run(args.case, args.mode, args.batch_id)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    summarize(data)
