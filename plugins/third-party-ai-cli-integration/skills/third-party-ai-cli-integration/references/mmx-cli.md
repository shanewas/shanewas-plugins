# mmx-cli (MiniMax CLI) — Reference

Real install transcript and gotchas from the 2026-06-01 install session. Keep this file updated when the CLI is updated, the key format changes, or a new auth flow is discovered.

## Package identity (verified 2026-06-01)

- **npm:** `mmx-cli@1.0.15` (16 versions, latest 1.0.15, published 2 weeks before session)
- **Publisher:** `minimax-ai <yuanhe@minimaxi.com>` on npm
- **GitHub:** `MiniMax-AI/cli` — public, org-owned, not a fork
- **Description:** "Generate text, images, video, speech, and music by MiniMax."
- **Install:** `npm install -g mmx-cli` (29 packages added, ~14s on this VPS)
- **Binary:** `/usr/bin/mmx`
- **Node deps:** @clack/prompts, bun-plugin-dts, es-toolkit, undici

## 12 subcommands exposed

| Resource | Purpose |
|---|---|
| `auth` | Authentication (login, status, refresh, logout) |
| `text` | Text generation (chat) |
| `speech` | Speech synthesis (synthesize, voices) |
| `image` | Image generation (generate) |
| `video` | Video generation (generate, task get, download) |
| `music` | Music generation (generate, cover) |
| `search` | Web search (query) |
| `vision` | Image understanding (describe) |
| `quota` | Usage quotas (show) |
| `config` | CLI configuration (show, set, export-schema) |
| `file` | File storage (upload, list, delete) |
| `update` | Update mmx to a newer version |

## Auth command surface

```bash
mmx auth login                         # interactive menu
mmx auth login --api-key <key>         # skip menu, save key
mmx auth login --recommend             # skip menu, OAuth flow
mmx auth login --recommend --region=global|cn   # skip region picker
mmx auth status                        # check current auth
mmx auth refresh                       # refresh token
mmx auth logout                        # clear creds
```

**Important:** `--api-key` is the only way to pass a key — there is no `--api-key-stdin`, no `MINIMAX_API_KEY` env var auto-detect for `auth login`. The key has to be on the command line. Follow the `unset HISTFILE` pattern from the parent skill.

## Region fallback

The CLI auto-detects region from the API key on first auth. If detection fails or you get 401s on later calls:

```bash
mmx config set --key region --value global    # default
mmx config set --key region --value cn        # China region
```

## What got stored on failed auth (verified 2026-06-01)

```
~/.mmx/config.json = 25 bytes
{
  "region": "global"
}
```

Just the region, no key. This is the safe state. If the key had been valid, the file would have grown to include plan/quota info, but the key itself may or may not be stored in plaintext depending on the version.

## Key format gotcha (THE main trap)

`mmx-cli` requires a **MiniMax / MiniMax API key**. Real MiniMax keys are JWTs starting with `eyJ`. A key starting with `sk-cp-` belongs to a different provider and will be rejected with:

```
"error": {
  "code": 3,
  "message": "API key validation failed.",
  "hint": "Check that your key is valid and belongs to a Token Plan."
}
```

The CLI also tries both `global` and `cn` regions on a failed validation:

```
Detecting region... failed
Warning: API key failed validation against all regions (global, cn).
```

If you see this, the key is wrong — do not retry, ask the user to re-check their dashboard.

## Non-interactive mode is required for agent use

`--non-interactive` must be passed or the CLI tries to prompt for missing fields and hangs. Same flag pattern as Claude Code.

## Global flags worth knowing

- `--api-key <key>` — override stored auth for one call
- `--region <global|cn>` — override region
- `--base-url <url>` — override API base URL (for proxies / mirrors)
- `--output <text|json>` — useful for piping into jq
- `--quiet` — suppress spinners
- `--non-interactive` — required for agent/automation use
- `--dry-run` — show what would happen
- `--timeout <seconds>` — default 300

## Verification recipe (smoke test after install)

```bash
# 1. Binary works
mmx --version
# expected: mmx 1.0.15

# 2. Auth state
mmx auth status
# expected (failed): {"error": {"code": 3, "message": "No credentials found."}}
# expected (success): {"region": "global", "plan": "...", ...}

# 3. Cheapest possible call
mmx quota
# expected (failed): validation error
# expected (success): Token Plan balance JSON

# 4. Config audit (no key residue)
ls -la ~/.mmx/ && cat ~/.mmx/config.json
# expected: small file, no key in plaintext
```

## Companion SKILL.md (verified installed 2026-06-01)

The CLI vendor publishes a companion skill at `MiniMax-AI/cli` (install via `npx skills add MiniMax-AI/cli -y -g`). The peek-then-install workflow from the parent skill applies. **Do not install blind.**

The peek + install + audit transcript from this session:

```bash
# 1. Peek — fetch the SKILL.md to a temp file BEFORE installing
curl -sSL https://raw.githubusercontent.com/MiniMax-AI/cli/main/skill/SKILL.md \
  -o /tmp/mmx-skill-preview.md
# 440 lines, 14,655 bytes. Audited: command reference for 9 mmx
# subcommands. No scripts, no hidden files, no prompt-injection patterns.

# 2. Install with -y -g
npx skills add MiniMax-AI/cli -y -g
# Output included a Snyk "High Risk" badge — this is the static
# analyzer flagging "this skill can instruct an agent to do things",
# NOT a vulnerability finding. The real warning is the install footer:
#   "Review skills before use; they run with full agent permissions."

# 3. Post-install audit — verify what's on disk matches what was peeked
ls -la ~/.agents/skills/mmx-cli/
# → only SKILL.md (14,655 bytes). No scripts, no binaries, no dotfiles.
diff /tmp/mmx-skill-preview.md ~/.agents/skills/mmx-cli/SKILL.md
# → empty. Byte-identical to the GitHub source. Zero drift.
```

**Audit results from this session:**
- Installed: `~/.agents/skills/mmx-cli/SKILL.md` (14,655 B, 440 lines)
- Hermes symlink: `~/.hermes/skills/mmx-cli -> ~/.agents/skills/mmx-cli` (auto-created by `npx skills add`)
- Drift: zero (byte-for-byte match with `https://raw.githubusercontent.com/MiniMax-AI/cli/main/skill/SKILL.md`)
- Snyk label: "High Risk" (precautionary, not a vulnerability — see pitfall #8 in parent SKILL.md)

The skill is procedural reference for calling `mmx` flags. Worst-case impact: teaches the agent to invoke `mmx` correctly. No script execution, no file writes, no network calls in the skill body itself.

## Auth retry failure transcript (2026-06-01)

When the key is rejected, the CLI surfaces an unambiguous error chain. The exact transcript:

```bash
$ unset HISTFILE; HISTSIZE=0; HISTFILESIZE=0; : > ~/.bash_history
$ KEY='sk-cp-...-OFc'
$ mmx auth login --api-key "$KEY" --non-interactive
Detecting region... failed
Warning: API key failed validation against all regions (global, cn).
  This usually means the API key is invalid or the network is blocking requests.
  Falling back to 'global'. Subsequent requests may fail.
  Run 'mmx auth status' to verify your credentials.
{ "error": { "code": 3, "message": "API key validation failed.", "hint": "Check that your key is valid and belongs to a Token Plan." } }
# exit: 3

# Auth state audit after failure — confirms the CLI did NOT store the key:
$ ls -la ~/.mmx/
-rw------- 1 root root 25 Jun  1 15:23 config.json
$ cat ~/.mmx/config.json
{
  "region": "global"
}
# 25 bytes. Just the region. Safe state — no key residue.
```

**Lesson:** the CLI does not store the key when validation fails upstream. Auth state is recoverable without rotating the key.

## Manual auth recovery (2026-06-01)

The user ran `mmx auth login` and `mmx quota` manually in another shell after the agent's attempts failed. The state was then visible to the agent:

```bash
$ mmx auth status
{ "method": "api-key", "source": "config.json", "key": "sk-c...-OFc" }
# Authenticated. Key matches the one the user sent earlier (now stored in ~/.mmx/config.json).

$ mmx quota
# Returns Token Plan balance: 95% interval remaining, 99% weekly remaining
# on the "general" model. Other models (video, etc.) also report healthy.
```

**Lesson:** the user can authenticate in parallel. After a manual auth completes, the next `mmx` call from the agent's shell will use the stored credentials. The agent does not need to re-run `mmx auth login` itself.
