---
name: autonomous-execution-permission-preflight
description: "Check that the scheduled, delegated or relaunched executor itself holds the approvals and sign in the work needs, and use the designated device, browser or network route before launching autonomous work or declaring a device or service unavailable."
---

# Autonomous Execution Permission Preflight

## Name the executor before you promise the work

- Write down which executor will actually do the work, such as this live session, a scheduled job, a relaunched copy or a delegated agent.

- List every service the work touches and the action it needs there, such as reading, moving, writing or posting, before you launch anything.

- Treat approval given to one executor as approval for that executor only, and never assume a scheduled job or a relaunched copy inherits a live session approval.

## Use the designated access route first

- Name the designated device, browser, network route or entry point from the task and the standing notes before you start, and treat a similarly named browser, device or extension as a different route.

- Run one harmless read through the designated route before you start the work or report the device or service unavailable.

- Never declare a device or service offline or unavailable from a non-designated route alone. Report only that the route you tried failed and that the designated route is still unchecked.

- Try the recorded recovery step for the designated route when the harmless read fails, then recheck through that route and report the exact step that still fails.

- Avoid a silent fallback to another route unless the user or the standing notes allow that fallback for this work.

- Write the designated route and the harmless read into the scheduled job or delegated task instructions, and verify the first run used that route.

## Test the executor own access

- Run one harmless read through the executor itself for each service the work needs, and confirm the executor reaches the right account and data before the real work starts.

- Check how long each approval or sign in lasts when the work runs unattended, and flag any approval that expires before the work can finish.

- Stop before launch when the executor lacks access, and tell the user the exact setting, sign in or approval only they can grant, rather than launching work that will stall unseen.

- Batch the work so the parts that need the user present finish inside the approval window, and leave the rest for a run the executor can complete alone.

## Launch and watch for permission stalls

- Record the preflight result in the job or task state, naming the executor, the designated route, the services checked and any expiry you found.

- Check the first real run of the executor after launch and confirm items are moving and the designated route was used, rather than trusting that the job started.

- Report a permission stall as blocked on the named approval, with the count done and the count left, instead of relaunching copies that will hit the same wall.

- Remove or pause a checker that only repeats a failed permission state, so it cannot fail silently in a loop while the user sleeps.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split a long job into an attended part that uses the live approval and an unattended part that needs no approval, when the service allows that split.

- Ask the user to grant the durable permission setting once, before the first overnight run, rather than asking again at every relaunch.
