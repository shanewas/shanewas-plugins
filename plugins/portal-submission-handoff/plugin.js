export const plugin = async (ctx) => {
  return {
    name: "portal-submission-handoff",
    description: "Complete a government or institutional web portal submission that may fail silently, by inventorying every field, verifying whether anything was recorded, and handing the final click to the user when a native dialog blocks automation.",
    version: "1.1.0"
  };
};
