# Worked Example: MRAgent-OSS 4-Phase Pipeline (June 2026)

This is the actual transcript of an autonomous-oss-build session for MRAgent-OSS, a
pluggable memory layer implementing arxiv:2606.06036. Captures every subagent brief,
the synthesis SPEC.md, the debate, and the per-phase verification — all in the format
that the skill prescribes.

---

## User prompt

> New agentic memory framework uses 118K tokens per query. LangMem burns through
> 3.26M. VentureBeat ... Explain

> How to build this for oss pluggable with Claude code or open code or Hermes etc,
> plan and build autonomously, decision stuff create multiple sub agents and debate
> and decide. Don't stop till oss is fully stable and release worthy

The first turn was explanation (not a build). The second turn was the autonomous-build
trigger: explicit "plan and build autonomously," "create multiple sub agents and
debate," "don't stop till release worthy." That language is the autonomous-oss-build
trigger.

---

## Phase 1: Research (2 parallel subagents)

Both dispatched in a single `delegate_task(tasks=[...])` batch. Total wall time: ~7 min.

### Subagent A — Paper deep-read (verbatim brief)

```
Read the MRAgent paper (arxiv 2606.06036) from https://arxiv.org/abs/2606.06036
and produce a precise algorithm spec I can hand to a coding agent.

REQUIREMENTS:
1. Fetch the abstract page (try web_extract first; if it returns only summary,
   try the PDF URL https://arxiv.org/pdf/2606.06036). If both fail, fetch the
   GitHub repo https://github.com/Ji-shuo/MRAgent README and any code/docs there.
2. Return a structured spec covering:
   - Graph schema: exact node types (Cue, Tag, Content), their fields, edge
     types and properties, multi-granular layers (episodic vs semantic memory)
   - Ingestion pipeline: how raw interactions become Cues/Tags/Content
   - Retrieval algorithm: exact pseudocode for the two-stage Cue→Tag→Content
     walk, how pruning happens, how cues get updated after each iteration,
     the stopping condition
   - Prompt templates: the actual system + user prompts used for extraction
     and for retrieval reasoning
   - Benchmark setup: LoCoMo and LongMemEval exact dataset names, evaluation
     harness, what "118K tokens" measures, how baselines were configured
   - Implementation hints: storage backend, language of reference impl, async or sync
   - Reproducibility gaps: anything vague or omitted that a re-implementer would guess
3. Output as Markdown. No fluff. Dense, technical, actionable.
4. Include VERIFICATION: list exact URLs fetched and 1-line summary of what each
   returned. Non-negotiable.
```

Result: 11 URLs fetched, full source of 7 reference impl files cross-referenced.
13 reproducibility gaps documented. Paper's 118K vs 3.26M claim flagged as not
explicitly measured in code — needs instrumentation.

### Subagent B — OSS landscape survey (verbatim brief)

```
Survey existing open-source agentic memory frameworks for MRAgent-OSS positioning.

TARGET FRAMEWORKS:
1. LangMem (github.com/langchain-ai/langmem)
2. Mem0 (github.com/mem0ai/mem0)
3. Letta (github.com/letta-ai/letta)
4. A-MEM (github.com/WujiangXu/A-MEM)
5. Zep/Graphiti (github.com/getzep/graphiti)
6. Cognee (github.com/topoteretes/cognee)
7. Memoripy (resolved: github.com/caspianmoon/memoripy — original URL was 404)
8. Hermes-agent's Hindsight — API contract only

FOR EACH: positioning, stars/activity, storage backend, retrieval strategy,
token efficiency claim, pluggability outside native framework, key weakness.

THEN: synthesize "design implications for MRAgent-OSS" — what gaps the existing
landscape leaves that mid-reasoning pruning can fill, and what mistakes to not
repeat.

VERIFICATION: list every URL fetched. No fabrication.
```

Result: 8 frameworks profiled, 8 anti-patterns to avoid named (vendor pull from
Mem0/Zep, op weight from Letta, ingest cost from A-MEM, framework-shaped API from
LangMem/Letta, three-verb CRUD from Hindsight, etc.). Plug-into-any-framework
positioning validated against the matrix.

### Phase 1 verification

Both briefs returned with VERIFICATION tables. URL counts matched the briefs.
No fabrication signals. Proceed to Phase 2.

---

## Phase 2: Synthesize (main thread, no subagent)

Main thread wrote `/root/mragent/SPEC.md` (8.3KB) by cross-referencing both briefs:

- **§1 Problem & differentiation** ← from Subagent B's landscape matrix
- **§2 Algorithm** ← from Subagent A's verbatim code references, with the paper's
  CTC graph schema as the data model
- **§3 OSS design decisions** ← placeholder for Phase 3 debate outcomes
- **§4 Architecture** ← file tree inferred from Subagent A's reference impl layout
- **§5 Pluggability bar** ← from Subagent B's "must work without these installed" list
- **§6 Anti-patterns** ← verbatim from Subagent B's landscape brief
- **§7 Release criteria** ← composed from release-worthy goal in user prompt
- **§8 Out of scope** ← explicit non-goals to prevent scope creep

SPEC.md committed before Phase 3 (`git init`, `git add`, `git commit`).

---

## Phase 3: Debate (2 parallel subagents with opposing POSITIONs)

### Subagent A — Minimalist advocate (verbatim brief)

```
You are an advocate for minimalism. Argue for the smallest possible MRAgent-OSS
that still solves the problem. Read /root/mragent/SPEC.md.

POSITION: MRAgent-OSS v0.1 should be ONLY a Python library + a single CLI command.
NO MCP server, NO adapters for Claude Code/OpenCode/Hermes/LangGraph, NO benchmarks
in the main package, NO Postgres storage. Just the core CTC graph, the retrieval
loop, and a `mragent query` CLI. Adapters come later as separate packages.

Build the strongest case: speed-to-stable, Mem0's CLI-first adoption pattern,
A-MEM's research-repo failure, MCP as a tax, benchmarks as a tax, pluggability =
"can be imported", Storage ABC sufficient.

Cite specific landscape brief points. End with EXACT minimal v0.1 surface — file
tree, public API, CLI commands, ~3 commands only. Be ruthless.
```

### Subagent B — Full-platform devil's advocate (verbatim brief)

```
You are the devil's advocate against minimalism. Read /root/mragent/SPEC.md.

POSITION: MRAgent-OSS v0.1 MUST ship the full platform — Python library, MCP
server, at least 3 host adapters (Claude Code, OpenCode, Hermes), CLI, AND a
reproducible benchmark harness. Anything less is a research repo.

Build the strongest case: "release worthy" = 10-min install in 3 frameworks,
MCP = 6 integrations (Claude Code/OpenCode/Cursor/Continue/Goose/Hermes),
benchmark = trust signal (A-MEM died because nobody could verify its numbers),
Storage ABC without second impl is a lie, Letta's lesson is "less op weight"
not "less features", GitHub discoverability needs demo.

Cite specific failure modes of library-only OSS releases. End with EXACT
minimal-but-complete v0.1 — file tree, every adapter's install path, every
benchmark command, verification steps. Be ruthless.
```

### Main thread's synthesis (decision written to SPEC.md §3)

After both briefs returned, I extracted:

| Point | Source | Decision |
|---|---|---|
| Storage ABC + 1 impl is "spec doc not feature" (B) | Both agreed B was right | Ship SQLite + Storage protocol in v0.1; Postgres is opt-in |
| MCP = 6 integrations (B) | B unique | Include MCP server in v0.1 |
| Benchmarks as trust signal (B) | Both agreed | Bench harness in main package, smallest fixture only |
| Library-first = research repo (B) | B unique | Include at least Claude Code + Hermes adapters in v0.1 |
| "pip install, works" bar (A) | Both agreed | `pip install mragent` + `mragent init` works with no other agent installed |
| Adapters as separate packages (A) | A unique | NOT adopted — ship them in main for v0.1, split later |
| Avoid A-MEM's per-insert LLM call (both) | Both agreed | Ingestion is async, batched, never per-insert |

Written to SPEC.md §3 as a Decision table. Phase 4 followed this table.

---

## Phase 4: Build + Ship

Decomposed into 6 sequential steps (see SKILL.md Phase 4). Each step is one
subagent dispatch with verification between steps. Not yet executed in this
session — captured here as the planned sequence, not the executed result.

(In the actual session, Phase 4 was started but the conversation ended in
Phase 3. The pattern document here shows the intended Phase 4 shape, not the
verified-execution transcript.)

---

## Lessons from this session

1. **The verification gate caught nothing in this run** — both research subagents
   returned clean URL tables. But the gate was cheap to include (~5 lines in each
   brief) and protects against future session drift.
2. **Phase 3 debate surfaced the Storage ABC disagreement** — neither side mentioned
   it before, but the devil's advocate argued it and the minimalist conceded. That's
   the value of the debate pattern: cross-pollination of concerns, not just
   rephrasing the same arguments.
3. **Phase 2 SPEC.md committed before Phase 3** — this is non-negotiable. The debate
   subagents read SPEC.md as input. If SPEC.md changed during/after the debate,
   their arguments would be moot.
4. **The user prompt "Explain" was a separate turn from the build trigger** — don't
   fire the autonomous-oss-build pipeline on an explanation request. Wait for the
   explicit "plan and build" / "don't stop till release" trigger language.
5. **The two research subagents fetched 11 + 15 = 26 URLs total** — that's the upper
   bound for a single-phase research burst. Anything more means scope is too broad
   for a single brief.

---

## Verification commands (per phase)

| Phase | Command(s) |
|---|---|
| 1 | `delegate_task` returns both briefs. Grep briefs for "VERIFICATION" header. Count URL rows. |
| 2 | `cat /root/<repo>/SPEC.md` has all 8 sections. `git log --oneline` shows SPEC.md commit. |
| 3 | Both debate briefs returned. SPEC.md §3 updated with Decision table. |
| 4 step 1 | `pip install -e .` succeeds. `python -c "from <pkg> import Memory"` returns no error. |
| 4 step 2 | Fixture ingest: `mragent ingest tests/fixtures/sample.jsonl` exits 0. `sqlite3 ~/.mragent/store.db "SELECT count(*) FROM episodes"` returns expected count. |
| 4 step 3 | `mragent query "what did Nate win?"` returns answer in <30s, logs show evidence gathered. |
| 4 step 4 | `mragent serve --mcp &` then JSON-RPC `tools/list` returns 7 tools. Smoke-test Claude Code adapter: `claude --mcp-config ~/.mragent/mcp.json` then ask "what's in memory?". |
| 4 step 5 | `pytest tests/ -q` green. `bench/run_locomo.py --cat 2 --limit 5` exits 0 with F1 ≥ paper baseline. |
| 4 step 6 | `gh repo view <owner>/<repo>` shows v0.1.0 tag. `pip index versions <pkg>` shows v0.1.0 (if PyPI published). |