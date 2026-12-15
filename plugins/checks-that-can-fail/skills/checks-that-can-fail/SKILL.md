---
name: checks-that-can-fail
description: "Design every verification check and regression test so it can fail, by proving it fails on bad input and asserting exact values, so a passing check means the guarded thing actually works."
---

# Checks That Can Fail

## Never force a check to pass

- Write a verification command so its exit code reflects the result, and never append a fallback that forces success such as `|| true`, `|| echo clean` or `|| :`.

- Read the exit code of the command that does the checking, not the exit code of a fallback, a pipe tail or a wrapper that always succeeds.

- Add `set -o pipefail` at the top of a shell check script so a failure in any stage of a pipeline fails the script instead of hiding behind the last stage.

- Treat a check that reports clean while its target is known to be broken as a broken check, and fix the check before trusting any result from it.

## Assert the exact value

- Assert the full constructed value, such as the complete request URL, the full file path or the whole string, and never assert only a suffix, a substring or a prefix of it.

- Compare the value against the real expected value from the live configuration or the specification, not against a fragment the code itself produced.

- Check the parts that differ between the wrong value and the right one, such as the leading path segment of a URL, because a check that only looks at the shared tail passes for both.

- Rewrite an assertion that passes on both the wrong value and the right value, and do not report a pass from it.

## Prove the check fails before trusting its pass

- Break the guarded thing first, or feed the check a known bad input, and watch the check fail before you trust any pass from it.

- Restore the good state and watch the same check pass, and record both runs with their outputs when you report the result.

- Run a new regression test against the broken state first and confirm it fails, then apply the fix and confirm it passes, so the test is proven to guard the defect.

- Rerun the failing proof whenever you change how the check is written, because an edit to the check can silently remove its ability to fail.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pair this skill with post-fix adversarial verification, which re-verifies a shipped fix after the fact, while this skill governs how the check itself is written.

- Prefer one check that is proven to fail on the defect over several unproven checks, because unproven checks add confidence without adding proof.
