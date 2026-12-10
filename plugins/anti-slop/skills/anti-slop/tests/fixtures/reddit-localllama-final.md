# Final — copied from oss-promotion-plan/REDDIT-LOCALLLAMA.md (2026-12-10)

Agent Browser Bridge is a local server that connects an AI agent to the browser window that is already open on the user's computer. Nothing runs on a cloud service.

A Python package, installed with pip install agent-browser-bridge, runs a daemon that listens on 127.0.0.1 only. A browser add-on for Edge or Chrome connects to the daemon after the user pastes in a pairing token.

The agent sees the page as a list of its buttons, fields and text, with a short label on each item. It acts on the labels. If the page has changed since the list was taken, the action fails instead of clicking a different item.

Any tool that speaks MCP can use it after agent-bridge setup registers the server, and the same actions are available from the command line for tools that do not. The bridge does not depend on which model the agent uses.

A label on the page shows what the agent is doing. Typing in the page or clicking the label pauses the agent on that tab, and only the user can resume it. Password fields are masked and get no label, so the agent cannot fill them.

The package has no third-party dependencies. An optional extra adds mouse, keyboard and screenshot control outside the browser on Windows.
