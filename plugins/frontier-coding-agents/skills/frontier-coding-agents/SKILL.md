---
name: frontier-coding-agents
description: "Delegate complex coding tasks to external agents (Grok Build, OpenCode, etc.) with structured delegation."
version: 1.2.0
tags: [delegation, frontier, grok, opencode, coding-agents, multi-model]
---

# Frontier Coding Agents

Use external frontier coding agents (especially **Grok Build CLI** and **OpenCode**) for high-complexity development tasks that benefit from strong planning, parallel exploration, or different model strengths.

## When to Delegate

Trigger delegation when the task matches any of these:

- Large-scale refactors or architecture changes
- Multi-step implementation requiring planning + review
- Tasks that benefit from parallel subagent exploration
- Deep debugging or performance optimization
- Generating production-grade code with clean diffs

**Default behavior**: The main agent (Nova) **never** performs coding, implementation, or specialist work. All coding and frontier-level development tasks must be delegated. The main agent only orchestrates, creates task lists/specs, delegates via `delegate_task` or OpenCode/Grok Build CLI, reviews output, and presents results.

## Recommended Tools

| Tool              | Best For                              | Mode                  |
|-------------------|---------------------------------------|-----------------------|
| Grok Build CLI    | Complex planning, parallel subagents, clean diffs | Plan → Review → Approve |
| OpenCode          | Faster iteration, lighter tasks       | Direct execution      |

## Workflow Pattern

1. **Assess complexity** — If the task would benefit from structured planning or parallel work, suggest using Grok Build CLI or OpenCode.
2. **Provide context** — Pass relevant files, project conventions (`AGENTS.md`, existing skills, MCP servers), and the full spec if available.
3. **Write a proper task list first** — Always create a clear, numbered, phase-based task list in a markdown file before delegating. Include:
   - Phases with numbered tasks
   - Success criteria per phase
   - List of files to touch (so the agent knows scope without re-scanning)
   - A **"Dont" section** listing prohibited actions (commit, push, create PRs, run production commands)
   - Store the file at `.hermes/<milestone>-tasklist.md` — keeps it near the repo root without pollinating the repo
4. **Hand off to OpenCode** — Use terminal subprocess (`$HOME/.opencode/bin/opencode run '...'`) with `--file .hermes/<tasklist>.md` to attach the task list. Include `--variant high` for complex multi-file work requiring reasoning depth, and `--model ollama-cloud/deepseek-v4-pro` for real work. Set `timeout=600` for complex tasks spanning 4+ files. Do NOT use `delegate_task` with `acp_command='opencode'` — OpenCode's ACP mode is HTTP-server based (no `--stdio` support), incompatible with Hermes' stdio-based ACP client. See the `opencode` skill for ACP details.
5. **Review diffs and test** — After OpenCode completes (or times out):
   - Run `git diff --stat` to see what actually changed
   - Run compile checks: `python -m py_compile <files>` for all changed modules
   - Run the new tests with a timeout: `timeout 30 python -m pytest <new_test_files> -v -q`
   - Fix hanging async tests (see Pitfalls)
6. **Parallel delegation** — For large investigations, spawn multiple focused subagents (max 2 concurrent for this user).

## Multi-Release Roadmap Pattern

For "take this all the way to vX.0.0" requests spanning 10+ milestones:

1. **Read the full roadmap scope first** — Delegate a subagent to `gh issue view` every milestone issue and produce a structured summary with phases, acceptance criteria, and dependency chain.
2. **Close stale PRs** — Before implementing, check for open PRs that are superseded by merged releases. Close them with a note.
3. **Batch milestones into groups of 2-3** — Do NOT implement one milestone at a time. Group related milestones:
   - Group A: v1.2.0 (workflow intelligence) + v1.3.0 (orchestration) — both touch workflow modules
   - Group B: v1.4.0 (security) + v1.5.0 (scale) + v1.6.0 (SDK) — infrastructure layer
   - Group C: v1.7.0 (browser) + v1.8.0 (adaptive) + v1.9.0 (migration) + v2.0.0 (GA) — final stretch
4. **Per-group task list** — Store at `.hermes/<group>-tasklist.md` with each milestone's phases, files to touch, and acceptance criteria.
5. **Delegate to OpenCode** — One `opencode run` per group with `--file .hermes/<group>-tasklist.md`, `--model ollama-cloud/deepseek-v4-pro`, `--variant high`, `timeout=600`.
6. **Per-group verification** — After each OpenCode run:
   - `git diff --stat` to see what landed
   - `python -m py_compile` on every changed file (OpenCode can produce syntax errors)
   - `timeout 30 python -m pytest <new_test_files> -v -q` to run new tests
   - Fix any test failures directly with `patch` — do NOT re-delegate to OpenCode
7. **Commit and tag each batch** — One commit per batch with all milestone versions mentioned. Tag each version separately.
8. **Final Clawpatch review** — Run ONE comprehensive review pass after ALL milestones are implemented. Per-milestone Clawpatch gates at this scale are impractical (too many iterations).

**User Preference (embedded 2026-05-21):** When the user says "write proper task list and hand off for opencode to work on this", immediately create a detailed markdown task list with phases, success criteria, and constraints, then delegate the implementation to OpenCode. Do not implement directly unless explicitly asked. This is the preferred workflow for coding and complex development tasks.

## Integration Notes

- Grok Build CLI respects existing project structure and can pick up plugins, hooks, and skills.
- It supports headless mode (`-p`) for automation.
- It has native support for worktree-based parallel subagents.
- **`grok -p` can do multi-file read-modify-verify in one shot.** Despite being "single-turn", it reads files, analyzes structure, makes surgical modifications, and self-verifies (e.g. `python -c "from module import Class; print('OK')"`). Proven on a 370-line Python file in this session. Use for focused code changes on 1-2 files. Keep prompts under ~2000 chars and focused on a single goal.
- **`grok -p --prompt-file` is the proven pattern for complex multi-file builds.** ASB Cloud API Phase 0, Phase 1, and Phase 2 were all built by writing a task spec file at `.hermes/<phase>-tasklist.md` and running: `grok -p --prompt-file .hermes/<phase>-tasklist.md --model grok-build --no-plan --permission-mode dontAsk`. The `--model grok-build` flag (only valid model) and `--permission-mode dontAsk` go at the top level, after `-p`. The `grokk` subcommand is NOT needed — `-p` IS the single-turn agent mode.
- **Only `grok-build` model is available.** `grok-4`, `grok-3`, `grok-2` all return "unknown model id". The `--model` flag on `grok -p` works; `--model` on `grok agent headless` does not (that subcommand doesn't accept `--model`).
- **If `grok -p` times out (120s default), split the work.** A prompt asking to read 3 files + write 2 files + verify may exceed single-turn timeout. Split into separate `grok -p` calls per goal.
- **Process cleanup after grok failures.** Stale `grok agent stdio`/`grok agent headless` processes can linger after timeout/kill. Clean up with `pkill -f "grok agent"` before retrying.

See `references/grok-build-cli.md` for current details on Grok Build CLI capabilities and usage patterns.

## Pitfalls to Avoid

- Do not delegate small, well-defined tasks — overhead is not worth it.
- Always review plans and diffs on complex work.
- When using Grok Build CLI, prefer Plan mode for anything involving multiple files or architectural decisions.
- **"Use grok" = Grok Build CLI, not OpenRouter.** When the user says "use grok to build this" or "use grok agent", they mean the `grok` terminal CLI tool (Grok Build CLI), NOT routing through OpenRouter with a Grok model. Do not set up OpenRouter configs or API keys when the user asks for Grok — run `grok -p` or `grok --cwd ...` directly. This is a hard distinction: the Grok CLI is a separate xAI product with its own auth budget, not an LLM accessible via other providers.
- **Use `grok -p` NOT `grok agent headless`.** `grok -p` IS a full agent with file read/write/exec tool access despite being "single-turn" — it can write production code, create files, and run commands in one shot. `grok agent headless` is NOT a headless agent — it starts a WebSocket relay server that waits for a browser to connect. These are completely different tools with swapped-sounding names. Always use `grok -p` for Hermes integration.
- **Do not use `delegate_task` with `acp_command='grok'`.** Hermes' ACP client is designed for OpenCode/Copilot's stdio ACP protocol. Grok's `grok agent stdio` speaks ACP but `delegate_task(acp_command='grok', acp_args=['agent', 'stdio'])` times out at 600s — the integration is not reliable. Instead, use `grok -p "task"` via regular `terminal()`.
- **Grok TUI can hang on MCP connection at startup.** The "Connecting MCPs (0/1)…" spinner stalls at 0.81% even with no MCP config. Workaround: kill and retry, or skip TUI and use `grok -p` instead.
- **Compile-check every changed file after a batched OpenCode run.** In multi-file edit mode, OpenCode can merge a comment onto the same line as an assignment statement, producing `self.x = val (comment)` — a syntax error. Always `python -m py_compile <each_changed_file>` after a batch run. Fix immediately with `patch`; do NOT re-delegate to OpenCode for one-line syntax fixes.
- **Hanging async tests are the most common post-OpenCode failure in milestone batches.** OpenCode writes tests that call `asyncio.sleep()` for real wall-clock delays when testing rate limiters with tight `requests_per_minute=1` configs. After each batch, run `timeout 10 python -m pytest <new_test_file>::<suspicious_class>` to isolate hangs. Fix by raising rate limits to 100+ or using internal-state assertions instead of actually calling the limiter.
- **Stray artifact commit is a risk with milestone batches.** OpenCode may create `checkpoints/` directories, temp JSON files, or `__pycache__/` entries during testing. Before committing a batch, check for unexpected new directories with `git status --short | grep '^??'`. Add to `.gitignore` and `git rm --cached` if needed.