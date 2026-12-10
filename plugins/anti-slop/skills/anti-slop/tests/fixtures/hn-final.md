# Final version — copied from oss-promotion-plan/HN-ABB-DRAFT.md (2026-12-10)
# Must pass the human-perspective checks. The pip-install / command lines
# are code and are exempt (detector masks code spans).

I wrote this because Claude Code kept needing pages that were open in my browser and nowhere else. Admin panels behind a company login, that kind of thing. The headless browser it could drive started with no session, so it stopped at the login page. I wanted the agent in the tab I already had open.

    pip install agent-browser-bridge

A snapshot is a list of the buttons, fields and text on the page. Every item has a label like e5, and the agent clicks by label. If the page changed since the snapshot, the click fails and says so. I would rather have that than a click landing on the wrong button.

Version 4.6.0 added a control lock. Typing in the page, clicking the pill at the top of the tab, or pressing Alt+Shift+B pauses the agent on that tab. Only the person at the keyboard can resume it. That went in after I watched an agent keep working on a tab I had already taken over to fix something myself.

The limit is the obvious one. An agent that can click in your logged-in browser can do damage in it. The token and the lock reduce that, they do not remove it. I only run agents I trust against it, and I would not install it on a machine I share.
