---
name: work-repo-personal-artifact-gate
description: "Keep personal URLs, accounts and paths out of work or third party repositories by vendoring needed tools in repo and scanning the diff and the branch history before any push or pull request."
---

# Work Repo Personal Artifact Gate

## Classify the repo before adding a tool or link

- Identify who owns the target repository before adding any external script, tool or download link, and treat work owned and third party owned repos as surfaces where personal artifacts do not belong.

- List the personal identifiers that must never land in that repo, such as personal repository URLs, raw file URLs under a personal account, personal account names, personal email addresses and home directory paths.

- Treat CI workflows, docs, comments and config files as code for this check, because a personal link hides as easily in a workflow download step as in source.

## Vendor instead of linking

- Copy a needed tool into the repo itself, under its own tools or checks path, instead of downloading it from a personal repository at build or CI time.

- Point the workflow or build step at the in repo copy and run the repo checks to prove the vendored copy works from that path.

- Keep any licence or attribution the copied tool carries, and stop and ask the user when the licence or provenance is unclear rather than linking the personal source.

- Extract only the needed logic into the repo when the whole tool is too large to vendor, rather than reaching back to the personal copy at run time.

## Scan the diff and the history

- Search the staged diff for personal URLs, account names and home paths before every commit or push to a work or third party repo.

- Search the whole branch history as well as the working tree, because a fix commit that removes a string leaves that string in every earlier commit that carried it.

- Check branches and pull requests that inherited the change through branching or merging, because one leaked line propagates to child branches without being typed again.

- Report a leak as fully closed only when the working tree search and the history search both return nothing, and name the history rewrite and force push as still outstanding when earlier commits still carry the string.

- State plainly who has to run a history rewrite when account or sign in limits keep you from running it, instead of calling the leak fixed from the content fix alone.

## Verify before calling it done

- Re-run the personal artifact search after vendoring or removing a link and confirm it returns nothing on the branch you are about to push.

- Confirm the repo checks pass with the vendored copy in place, so the fix did not trade a personal link for a broken workflow.

- Report what you searched, which branches you checked and whether the history is clean, next to the claim that the repo is clean.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use an organisation approved mirror or package for a shared tool when one exists, so the repo depends on an owner it is allowed to name.

- Add the personal artifact patterns to the repo own pre push check when the repo already has one, so the scan runs without anyone remembering it.
