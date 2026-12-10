# Voice sample — agent-browser-bridge README opening (San's own words)

Agent Browser Bridge lets an AI assistant use the browser you already have open. It works in your real tabs, with your logins already in place, instead of opening a fresh browser that starts signed out of everything.

It has two parts: a browser extension, and a Python package that runs a small background program (the daemon) on your computer. Your AI tool talks to the daemon, the daemon talks to the extension, and the extension works in your tabs. Nothing runs in the cloud, and nothing leaves your machine.

Your assistant reads the page as a snapshot: a plain list of the buttons, fields and text on the page, each item carrying a short label such as e5. It acts on those labels, so click e5 presses the button it named in the list rather than guessing from the screen. If the page has changed since the snapshot, the action fails with a clear error instead of clicking the wrong thing.
