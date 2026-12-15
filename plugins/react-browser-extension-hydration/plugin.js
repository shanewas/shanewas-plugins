export const plugin = async (ctx) => {
  return {
    name: "react-browser-extension-hydration",
    description: "Fix React form hydration mismatch caused by browser extensions (LastPass, 1Password, Bitwarden, Dashlane) injecting DOM into form fields after page load. Class-level fix pattern with mount-gate + Rules of Hooks ordering, plus a reliable headless-browser verification path.",
    version: "1.1.0"
  };
};
