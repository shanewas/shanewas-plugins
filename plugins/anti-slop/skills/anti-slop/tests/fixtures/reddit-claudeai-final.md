# Final — copied from oss-promotion-plan/REDDIT-CLAUDEAI.md (2026-12-10)
# Built on the r/SideProject text San approved and posted 2026-11-17.

When an AI assistant browses the web, it usually works in a fresh window that is logged out of every site. The pages where people actually need help are the ones where they are already signed in.

Agent Browser Bridge works in the window that is already open instead. Setup takes one command, pip install agent-browser-bridge, along with a small browser add-on for Edge or Chrome. Running agent-bridge setup then registers it as an MCP server, and Claude Code can work through the bridge without any config editing.

The assistant works from a list of the buttons and boxes on the page, and it clicks the item it selects from that list. A label on the page shows what the assistant is doing at any moment. It stops at once if the user clicks the label or starts typing, and only the user can start it again.

Everything runs on the user's own computer. Nothing is tracked, and passwords are never shown to the assistant.

Version 4.6.0 is out now. It adds the pause behaviour described above as a proper lock, so an agent command that arrives while the user has taken over waits instead of going through.
