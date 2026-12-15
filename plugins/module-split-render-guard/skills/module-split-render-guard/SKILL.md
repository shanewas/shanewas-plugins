---
name: module-split-render-guard
description: "Guard a split or extraction of a large code file with name resolution and render path checks before deploying, so missing imports that syntax checks and unit suites miss never reach production."
---

# Module Split Render Guard

## Scope the split before moving code

- List every module the split will create and every name each moved block uses from outside itself before extracting anything.

- Treat a green unit suite and a syntax check as insufficient evidence for a split, because neither proves that moved code can resolve its names or run its render paths.

- Keep the split staged so each stage can be guarded and deployed separately, and stop a stage that fails its own guard instead of carrying the failure into the next stage.

## Build the name resolution guard

- Add a mechanical check that every name used inside the new modules is declared in that module or imported into it.

- Run the guard against the tree as it was before the fix for any miss you repair, and keep the guard only when it fails on that broken tree and passes on the fixed tree.

- Keep the guard in the permanent test suite after the split lands, so a later extraction reuses it instead of rebuilding it from memory.

## Exercise every render path

- Add a harness that renders or invokes every feature module the split touched under a stub or test environment, and fail it on any reference error.

- Cover the paths the ordinary unit suite never executes, such as settings, dashboard and progress views, by naming them in the harness rather than trusting suite coverage claims.

- Run the full suite, the name guard and the render harness together after the final stage, and read the counts from that one run before claiming the split is safe.

## Deploy only after the guard passes

- Deploy only when the name guard and the render harness both pass on the exact tree being shipped.

- Check the live surface after deploying by opening the main views the split touched, not only by confirming the deploy itself succeeded.

- Report any name the guard cannot resolve as a split defect to fix in the tree, never as a follow up to watch in production.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer several small extractions with the guard run after each one over one large extraction guarded only at the end, because a small stage names the move that introduced a miss.

- Delay the split and measure first when the reason for splitting is performance, and split only the part the measurement actually implicates.
