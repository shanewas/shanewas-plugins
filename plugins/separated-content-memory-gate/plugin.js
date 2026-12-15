export const plugin = async (ctx) => {
  return {
    name: "separated-content-memory-gate",
    description: "Keep content from chats or topics the user has designated as separate out of central memory, daily logs, synced vaults, briefings and follow-ups by checking the source before any memory write or summary.",
    version: "1.1.0"
  };
};
