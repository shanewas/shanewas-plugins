---
name: coding-token-pool-preflight
description: "Verify the designated coding agent binary, model and token pool before launching delegated coding work so the work never runs on the wrong provider quota or a pay as you go key."
---

# Coding Agent Token Pool Preflight

## Name the pool before you launch anything

- Read the user's standing routing notes and the current task instructions to name the exact coding agent, binary, model and token pool the work is designated for.

- Treat similarly named coding products as different pools until you have verified otherwise, because a familiar name is not evidence of the right quota.

- State the designated pool back in the work log before the first delegated run, so a wrong pool is visible before tokens are spent.

## Verify the binary and its sign in

- Run the designated binary by its full path and check its version output before the first task, rather than trusting a name on the path.

- Check that a cached sign in for that binary already exists before launching work, without printing or copying any credential.

- Stop and hand the sign in back to the user when approval needs them present, because an approval code that expires before they act stores nothing and the run cannot proceed.

- Never fall back to another coding agent, another pool or a pay as you go API key when the designated one is unavailable, unless the user names that fallback.

## Recheck after any correction

- Stop all delegated coding runs the moment the user corrects the routing, and do not start another run until the preflight passes again.

- Record which pool each completed run actually used when you report progress, next to the work it produced.

- Verify test results yourself after delegated edits, so a routing fix never becomes the only check on the work.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pin the designated binary path and pool name at the top of the sprint or task state file, so every later session reads the verified values instead of rederiving them.

- Do one harmless version and sign in check at the start of a multi day sprint and reuse that result until the user changes the routing.
