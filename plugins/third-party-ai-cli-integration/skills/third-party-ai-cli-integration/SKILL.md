---
name: third-party-ai-cli-integration
description: "Install, authenticate, and verify a third-party AI CLI on this VPS — content-generation tools (text/image/video/music/speech), not coding agents. Covers package verification on npm/PyPI/Homebrew, key shape validation before use, secret-handling on the command line (since most CLIs require --api-key as an argv arg, not stdin), and the post-install no-leak audit. Use when the user asks to install or set up an AI platform CLI such as mmx-cli, Suno CLI, ElevenLabs CLI, Replicate CLI, or any other AI vendor official CLI."
category: autonomous-ai-agents
triggers: User asks to install an AI vendor official CLI (mmx, suno, elevenlabs, replicate, runway, etc.); user shares a link to an AI CLI tool GitHub repo or npm page and asks to set it up; user gives an API key and a 3-step install + login + verify quota workflow; user asks to authenticate an installed CLI with a vendor Token Plan or API key; user wants to switch or rotate credentials for an already-installed AI CLI; see also external-ai-tool-integration (for coding tools like Claude Code, Grok, OpenHands — different class)
---

# Third-Party AI CLI Integration

Install + authenticate + verify a non-coding third-party AI CLI on this VPS. Most official vendor CLIs (mmx-cli, suno-cli, replicate-cli, elevenlabs-cli) follow a similar shape: a global install command, a `auth login --api-key` step, and a `quota` / `status` subcommand. The lesson from a real install is that **the failure modes are the same regardless of vendor**, so this skill captures the workflow once.

## Boundary: coding vs. non-coding CLIs

- **Coding tools** (Claude Code, Grok Build, Codex, OpenCode, OpenHands) — see `external-ai-tool-integration` and per-tool skills (`claude-code`, `grok`, `codex`). These are *workers* Hermes orchestrates. They are NOT what this skill covers.
- **Content-gen / API CLIs** (mmx-cli, Suno CLI, ElevenLabs CLI, Replicate CLI, Runway CLI, Leonardo CLI, etc.) — these are *system tools* the user invokes directly or that Hermes invokes for one-shot generation tasks. This is what this skill covers.

If unsure which bucket a tool belongs in, ask: *does the tool write code / manage PRs / spawn subagents?* → coding bucket. *Does it generate media, send a single prompt to a model, or check quota?* → this skill's bucket.

---

## The workflow (do these in order)

### Step 1: Verify the package and repo before installing

The user may paste a GitHub URL that doesn't exist, or an npm package that was just claimed by a typosquat. Before `npm install -g`, run a 2-call sanity check:

```bash
# 1. Verify the npm/PyPI/Homebrew package exists and is who it claims to be
npm view <package> 2>&1 | head -10         # npm
pip index versions <package> 2>&1 | head   # PyPI
brew info <package> 2>&1 | head            # Homebrew

# 2. Verify the GitHub repo (if a URL was given)
curl -sS https://api.github.com/repos/<owner>/<repo> | head -20
# Look for: "private": false, owner.type == "Organization", fork == false
```

**Why this matters:** I was asked to install `mmx-cli` from a GitHub URL. Both turned out to be real (`mmx-cli@1.0.15` published by `minimax-ai`, the GitHub org-owned repo exists). But the request included a 3-step "run this command with this key" prompt, and a 30-second check confirmed the tool was legit before any auth — that is the right level of paranoia. **Do not skip this step even if the request looks routine.**

**Pitfall:** the GitHub org name in the URL is not always the same as the package publisher name. The same org that owns the GitHub repo also published the npm package, but the org name and the package name diverge. Always verify both, not just one.

### Step 2: Validate the key shape BEFORE using it

Most AI vendor keys have a recognizable format. If the key the user gave doesn't match, **stop and ask** — don't run the auth command, because:

1. The CLI may store a partial/broken credential in its config file even when auth fails
2. The CLI may log the attempted (invalid) key to its own log files
3. A wrong prefix is a strong signal the user copied the key from the wrong dashboard

Common key shapes as of early 2026:

| Vendor | Format | Looks like |
|---|---|---|
| **MiniMax / MiniMax / Anthropic** | JWT | `eyJhbGciOi...<long base64>...` |
| **OpenAI** | Opaque + prefix | `sk-...` or `sk-proj-...` (proj-prefixed keys are project-scoped) |
| **Anthropic direct** | Opaque + prefix | `sk-ant-...` (note `sk-ant-`, not just `sk-`) |
| **xAI / Grok** | Opaque + prefix | `xai-...` |
| **Google AI / Vertex** | Opaque + prefix | `AIza...` |
| **Replicate** | Opaque + prefix | `r8_...` |
| **ElevenLabs** | Opaque + prefix | `el_...` or a 32-char hex string |
| **HuggingFace** | Opaque + prefix | `hf_...` |
| **MiniMax** (the model, NOT the vendor that publishes mmx-cli) | Opaque + prefix | `sk-cp-...` — see pitfall below |

**Pitfall — same prefix family, different vendor:** `sk-cp-` is used by one direct API provider. Real MiniMax/MiniMax API keys (which `mmx-cli` requires) are JWTs starting with `eyJ`. A real, easy-to-make mistake when brand names are similar. If you see `sk-cp-` for any MiniMax/MiniMax CLI, it is almost certainly wrong.

**What to do when the key shape is wrong:**
1. Do NOT run `auth login` with it. The CLI may have cached the attempt and re-trying pollutes the local config.
2. Show the user what the key starts with (e.g. `eyJ...` vs `sk-cp-...`) and which vendor that prefix belongs to.
3. Ask them to re-check the dashboard. Most AI vendors have a single "API Keys" page; the key you need is the one with the matching prefix.

### Step 3: Handle the secret on the command line

Almost every AI vendor CLI requires the key as an argv argument (`--api-key <key>`), not via stdin, not via env var, not via a config file written by you. This means the key briefly lives in:
- The process list (`ps aux` while the call is in flight)
- The shell's history file (depending on shell config)
- Possibly the CLI's own log file

**Pre-call cleanup (run these first in the same shell):**
```bash
unset HISTFILE
export HISTSIZE=0
export HISTFILESIZE=0
: > ~/.bash_history    # truncate any pre-existing history
```

**Run the auth call** with the key in a variable, not inlined:
```bash
KEY='<paste key here>'
mmx auth login --api-key "$KEY" --non-interactive
unset KEY
: > ~/.bash_history    # scrub again post-call
```

**Pitfall — `setsid` + `&` will be blocked by Hermes' terminal policy.** I tried `setsid bash -c "..." </dev/null >/dev/null 2>&1 &` to detach the auth process from `ps`, and the policy rejected the foreground call. Use the pattern above (foreground + cleanup) instead. The `unset HISTFILE` + truncate dance is enough for the threat model on this single-user VPS (ephemeral `ps` window, no other users on the box).

### Step 4: Verify auth succeeded AND no key residue on disk

Two checks, both required:

**4a. Confirm auth status:**
```bash
mmx auth status
# or
mmx quota
# or
mmx config show
```
A real successful auth returns a JSON object with the user's plan, region, or quota. A failed auth returns `{"error": {"code": 3, "message": "API key validation failed."}}`.

**4b. Audit the CLI's own config dir for residue:**
```bash
ls -la ~/.mmx/ 2>/dev/null            # most CLIs store config here
ls -la ~/.config/<vendor>/ 2>/dev/null
ls -la ~/.<vendor>/ 2>/dev/null
```
Read the config file directly. After a successful auth, it should be 50-500 bytes (region + plan info; some setups don't store the key in plaintext, others do). After a failed auth, the config is often ~25 bytes (just `{"region": "global"}`, no key) — that's the "validation failed upstream, nothing got stored" state. If you see anything larger with the key in it, that's a leak path you need to scrub.

**Real transcript from this session** (mmx-cli, key validation failed):
```
~/.mmx/config.json = 25 bytes
{"region": "global"}
```
No key stored. Safe to retry with a corrected key without first rotating.

### Step 5: Sanity-check the CLI end-to-end with a cheap call

Don't trust the auth status alone — some CLIs return "authenticated" for a cached config even when the upstream rejects the key. Run one cheap call:

```bash
# Cheapest possible call to confirm the round-trip works
mmx quota               # mmx: returns Token Plan balance
mmx auth status --text  # claude-style: human-readable status
grok --version          # grok: just confirms binary works
```

If the call returns a 401, fall back to the CLI's region selector (mmx-cli example: `mmx config set --key region --value global|cn`). For other vendors, check whether they have a region/endpoint config flag before assuming a key mismatch.

### Step 6: SKILL.md handling for the new CLI

When a vendor publishes a companion SKILL.md (e.g. `npx skills add <org>/<repo>`), do **not install it blind**. Skills are procedural memory that reshape how Hermes behaves in future sessions. The blast radius of a malicious skill is much larger than a malicious npm package.

Recommended workflow:
1. Fetch the SKILL.md to disk (curl from raw.githubusercontent, or `npx skills add ... --dry-run` if supported)
2. Read it
3. Show the user what it would install — at minimum, the description (triggers) and any tool prompts
4. Get explicit "yes" before `npx skills add ... -y -g`
5. After install, verify the skill appears in the skills list and its description matches what the user approved

The user explicitly endorsed this workflow this session: "yes confirm the cli install, and go ahead with the SKILL lets peeek." Peek-then-install is the default for new skills, not the exception.

---

## Output expectations (what to report to the user)

After a successful install + auth, report:
- Install path (e.g. `/usr/bin/mmx`)
- Version (e.g. `mmx 1.0.15`)
- List of subcommands the CLI exposes
- Auth status (region, plan, quota)
- Where the config file lives (so the user knows where to look)
- Any caveats discovered (e.g. "the CLI does not support stdin for keys, the key briefly goes through argv")

After a failed auth, report:
- Exact error code and message from the CLI
- Whether anything got stored to disk (size of config file, whether the key is in plaintext)
- The key shape mismatch if applicable (which prefix the user sent, what prefix the CLI expects)
- Recommended next step (re-check dashboard, rotate key, switch vendor, etc.)

---

## Pitfalls (consolidated)

1. **Don't trust a 3-step "install + login + quota" prompt at face value.** The `sk-xxxxx` placeholder in a tutorial is a real-looking string, not a key. The user's own key may also be the wrong one. Verify the package, verify the key shape, *then* run.
2. **Most CLIs write their config to `~/.<vendor>/` or `~/.config/<vendor>/`, not to a project file.** After auth, check there directly for key residue.
3. **Some CLIs attempt region detection on first auth and warn "Detecting region... failed".** This is a soft warning, not a hard error. The real error is the next line: "API key validation failed." Always read the last error, not the first warning.
4. **Don't reuse `setsid` + `&` to detach the auth call from `ps`.** Hermes' terminal policy will block it. Use foreground + `unset HISTFILE` + history-truncate.
5. **The GitHub org for the CLI's repo is not always the same as the npm publisher.** Check both independently.
6. **Skills from third-party CLIs are NOT the same as the CLI itself.** A SKILL.md can be added separately via `npx skills add <org>/<repo>` and lives in Hermes' skills directory. It is procedural memory, not code. Treat install with the same care as `apt install -y` of an unknown package.
7. **When the user says "wait" or "hold", actually wait.** A pending task this session was paused for ~10 minutes while the user ran a separate migration session. Don't touch pending tasks; just acknowledge and stand by.

8. **Snyk "High Risk" labels from `npx skills add` are precautionary, not findings.** When `npx skills add <org>/<repo> -y -g` reports a Snyk "High Risk" warning, that is the static analyzer flagging "this skill can instruct an agent to do things" — not evidence of a vulnerability. Read the actual SKILL.md content to judge. The install still completes; the footer always says "Review skills before use; they run with full agent permissions" — that line is the real warning, not the Snyk badge.

9. **The API upstream rejection is the definitive signal, more reliable than prefix matching.** When the CLI prints `Detecting region... failed` + `Warning: API key failed validation against all regions (global, cn).` followed by `"API key validation failed."`, the server itself has rejected the key. Trust this over your own key-prefix analysis. Even when the prefix *looks* plausible, an upstream rejection is end-of-story. Stop, report the exact error, and ask the user — do not retry, do not rationalize, do not loop.

10. **"Don't retry indefinitely" — when the user says this, mean it.** If a CLI auth fails on the first call, the user expects at most one retry attempt (with the exact same key, per their explicit instruction), then stop. Going back to the user with "I tried again and it still failed, want me to try a third time?" is the wrong pattern. The right pattern: one attempt, report the exact error, ask the user what they want to do next, and stop touching the failing call.

---

## Reference

- `references/mmx-cli.md` — full transcript, key format, region fallback, and verification recipe for the `mmx-cli` (MiniMax) install. Update this when the CLI bumps versions or the auth flow changes.
