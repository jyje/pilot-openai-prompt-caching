"""Measure cached input tokens with a fixed prefix and variable suffix."""

import argparse
import os
from time import perf_counter

PREFIX = "Return only the owner of the requested service.\n" + "".join(
    f"service-{i:03d} belongs to team-{i % 11}.\n" for i in range(200)
)


def prompt(i):
    return PREFIX + f"Who owns service-{i:03d}?"


def benchmark(client, model):
    total = cached = 0
    for i in range(3):
        start = perf_counter()
        response = client.responses.create(
            model=model,
            input=prompt(i),
            reasoning={"effort": "none"},
            max_output_tokens=512,
            store=False,
        )
        elapsed = perf_counter() - start
        usage = response.usage
        hit = usage.input_tokens_details.cached_tokens
        total += usage.input_tokens
        cached += hit
        print(f"{i + 1}: {elapsed:.3f}s cached={hit}/{usage.input_tokens} {response.output_text}")
    return cached / total if total else 0.0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if args.live:
        from openai import OpenAI

        print(
            f"Cached input share: {benchmark(OpenAI(), os.getenv('OPENAI_MODEL', 'gpt-6-luna')):.1%}"
        )
    else:
        print(f"Shared prefix: {len(PREFIX)} characters. Preview of three suffixes:")
        for index in range(3):
            print(prompt(index)[len(PREFIX) :])
