# Prompt Engineering Patterns
1. **Role + task + constraints + output format** — be explicit about all four.
2. **Few-shot examples** — 2-3 good (and one bad) examples beat long instructions.
3. **Grounding** — "use only the context; say 'unknown' otherwise" to cut hallucination (RAG).
4. **Structured output** — request JSON with a schema; validate and retry on parse failure.
5. **Decompose** — plan, act, verify steps for agentic flows.
6. **Evaluate** — keep a golden set of prompts/expected answers; run on every prompt change.

## Example: incident summariser
```
You are an SRE assistant. Summarise the incident log below for executives.
Constraints: max 5 bullets, no jargon, include customer impact and ETA.
Output JSON: {"summary": [...], "impact": "...", "eta": "..."}
Log: <<<...>>>
```
