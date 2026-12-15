# Grok Build CLI — Key Details (2026-05)

**Source**: https://x.ai/news/grok-build-cli (May 14, 2026)

## Core Characteristics

- Terminal-based coding agent from xAI
- Early beta, available to SuperGrok Heavy subscribers
- Designed for professional engineering and complex tasks

## Key Features

- **Plan → Review → Approve** workflow
- Parallel subagent support with worktree isolation
- Respects existing project conventions (`AGENTS.md`, plugins, hooks, skills, MCP)
- Headless mode (`-p` flag) for scripting/automation
- Full ACP support

## Performance Characteristics (from announcement)

- Plan/review diff: ~21s, ~16.8k tokens
- Plugin search/install: ~31s
- Parallel subagent work: ~54s

## Usage Pattern for Hermes

When the user wants frontier-level work:
1. Propose using Grok Build CLI
2. Provide rich context (files, conventions, goals)
3. Prefer Plan mode for anything > 2-3 steps
4. Review the generated plan and diffs

## Shell Invocation Patterns

| Pattern | Command | Tool Access | Notes |
|---------|---------|-------------|-------|
| **Single-turn** (stdin) | `grok -p "prompt"` | Yes (read/write files, exec) | Best for Hermes — pipe prompt, get result, no TUI |
| **TUI interactive** | `grok --cwd /path` | Full agent | Hangs on startup "Connecting MCPs (0/1)…" — kill and retry |
| **Resume session** | `grok -c` | Full agent | Continue interrupted work |
| **Worktree agent** | `grok -w worktree-name` | Full agent | Parallel task in isolated git worktree |

### ✅ Single-turn Mode (`grok -p`) — Recommended for Hermes

`grok -p "prompt"` IS an agent with tool access — it can read files, write files, execute commands, and perform all agent operations. It's just limited to a single interaction turn. This is the most reliable way to use Grok from Hermes.

```bash
# Write a file
grok -p "Create /path/to/file.py with content: ..."

# Multi-file task in one prompt
grok -p "Read /path/to/file1.py and /path/to/file2.py, then create /path/to/output.py that combines their patterns"

# Full task: explore, understand, then create
grok -p "Step 1: Read src/a.py and src/b.py. Step 2: Create src/new.py that extends the pattern. Step 3: Verify it imports cleanly"
```

Key flags:
- `--always-approve` — auto-approve tool executions (use at top-level: `grok --always-approve -p "..."`)
- `-m, --model <ID>` — select model (e.g. `grok-build`, `grok-v3-latest`)
- `--cwd <path>` — set working directory
- `--reasoning-effort <level>` — for reasoning models

### ❌ `grok agent headless` — NOT What It Sounds Like

`grok agent headless` **does NOT run a headless agent**. Instead, it starts a **WebSocket relay server** and prints a URL like:

```
Grok Build (pager) - v0.2.3
Open Grok Build: https://grok.com/build (press Enter to open in browser)
```

It's designed for the Grok Build web pager mode — you open the URL in a browser which connects back via WebSocket. Not useful for automated Hermes integration.

Do NOT use this for headless automation. Use `grok -p` instead.

### ❌ `grok agent stdio` / ACP Mode — Unreliable

`grok agent stdio` speaks the ACP protocol (JSON messages over stdio). It expects valid JSON-LD handshake messages, not plain text:

```
ERROR failed to parse incoming message: expected value at line 1 column 1
```

**`delegate_task` with `acp_command='grok'` times out at 600s** — the integration is not reliable. Do NOT use this pattern.

Use `grok -p` via a regular terminal command instead.

### ⚠️ TUI Mode — MCP Connection Hang

When running `grok` (interactive TUI), it can hang at startup:

```
⠸ Connecting MCPs (0/1)… 0.0s      | 0.81% |
```

This happens even with no MCP servers configured (`~/.grok/mcp/` directory doesn't exist). The process stays running indefinitely with only a spinner visible. **Workaround:** kill the process and retry, or skip the TUI entirely and use `grok -p` instead.

## Config

- Location: `~/.grok/config.yaml` — contains OAuth token and `always-approve: true` setting
- No API keys needed in environment — Grok uses its own xAI auth

## User Preference

When the user says "use grok to build this" or "use grok agent", they mean **Grok Build CLI** (the `grok` terminal tool), NOT routing through OpenRouter or any other provider with a Grok model. The `grok` CLI is an autonomous coding agent with its own budget, not a model accessible via third-party APIs.

## Version

Current: `grok v0.2.3` (2026-05-27)

## Session Lessons (2026-05-27: Webwright + ASB integration)

- **`grok -p` handles multi-step read-modify-verify in one shot.** It was given a prompt to read a 370-line Python file, understand its structure, make surgical modifications (imports + exec globals injection), and self-verify with `python -c` import checks — all in one single-turn call. The `--check` flag adds automated verification steps.
- **Prompt length matters for timeout.** Complex prompts (>2000 chars, 3+ files to read) can timeout at the default 120s limit. Keep focused: one file, one modification goal, one verification. Split multi-file work into sequential `grok -p` calls.
- **Stale process cleanup is essential.** After failed/killed `grok agent stdio` or `grok agent headless` processes, run `pkill -f "grok agent"` before retrying. The ACTP-mode grok process (stdio) can hold file locks.
- **TUI does accept piped input via `process submit`** — the prompt text shows up in the input buffer. But the MCP connection hang (0.81%) still blocks execution. Workaround remains: use `grok -p` instead.

This reference captures the current state of Grok Build CLI as of May 2026.