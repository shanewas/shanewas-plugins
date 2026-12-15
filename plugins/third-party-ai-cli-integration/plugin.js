export const plugin = async (ctx) => {
  return {
    name: "third-party-ai-cli-integration",
    description: "Install, authenticate, and verify a third-party AI CLI on this VPS — content-generation tools (text/image/video/music/speech), not coding agents. Covers package verification on npm/PyPI/Homebrew, key shape validation before use, secret-handling on the command line (since most.",
    version: "1.1.0"
  };
};
