---
name: pr-content-verification-gate
description: "Verify every claim, table cell and template checklist item in a pull request title and description against its named source before posting or updating it."
---

# PR Content Verification Gate

## Name the source for every claim first

- List each factual claim the title and description will make, and name the source each one comes from before writing the text.

- Name the exact comparator for any comparison claim, such as the product version, build or ground truth file the numbers were measured against.

- Mark any claim you cannot measure as unmeasured in the draft, and leave it out of the posted text rather than presenting it as a result.

## Verify cell by cell and line by line

- Check every cell of any table in the description against its named source, one cell at a time, because a table built from a neighbouring version reads as measured while being wrong.

- Distinguish conversion success from content correctness in the wording, because a file that converts cleanly can still carry wrong content.

- Read the posted title and description back from the pull request page after saving, and compare them against the verified draft rather than trusting the save.

## Satisfy the repo template gate

- Read the repo pull request template and its automated checklist before posting, and tick every box the template gate requires.

- Treat an unticked box as a failing check when the repo checker requires all boxes, even when the unticked item looks optional in the text.

- Match the title and description conventions of the repo own merged pull requests, including language and plain language symptom wording, before inventing a new shape.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Draft the description from the verified measurement notes instead of from memory of the work, because the notes carry the comparator the memory drops.

- Post a smaller description with only verified claims over a complete looking one with unmeasured cells, because a dash is honest and a wrong number is not.
