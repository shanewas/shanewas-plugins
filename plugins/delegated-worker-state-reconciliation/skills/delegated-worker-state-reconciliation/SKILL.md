---
name: delegated-worker-state-reconciliation
description: "Reconcile the real state of work left by a delegated or background worker that crashed, timed out or reported inaccurately, by checking the tree, commits and deploy heads before reporting status or rerunning anything."
---

# Delegated Worker State Reconciliation

## Treat the worker report as unverified

- Treat a delegated or background worker report as a lead only when the worker crashed, timed out, stopped without a completion report or reported that it did not run.

- Write down the three states the work could be in before checking, covering nothing ran, part ran, and everything ran except the final step.

- Report no status and rerun nothing until the reconciliation below is done, because a rerun over a half finished state can duplicate commits, overwrite uncommitted fixes or repeat a deploy.

## Reconcile the tree, the history and the deploys

- Check the working tree state in the project the worker touched, and list any uncommitted or untracked changes it left behind.

- Check the recent commit history and the pushed head on the branch the worker used, and match each claimed fix to a commit that actually exists.

- Check the staging and production heads separately when the work deploys, because a worker can die after a staging deploy and before the production deploy.

- Compare the three readings against the worker report claim by claim, and name every claim the readings contradict.

## Act on the reconciled state only

- Ship, commit or deploy only the part the reconciliation proves is still missing, and leave verified landed work untouched.

- Preserve uncommitted changes a dead worker left behind until you have read them, because they may be the only copy of a finished fix.

- Split the final report into worker reported and independently verified, naming the tree state, the commit head and the deploy head you checked.

- Record the reconciled state where the next run will read it, so a later session does not reconcile the same worker twice or trust the original report.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Reconcile before the user wakes or asks when the worker ran overnight, so the summary they read first is already the verified one.

- Prefer reading the deploy head from the serving surface over a deploy log line, because the log can record an attempt the surface never received.
