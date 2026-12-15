export const plugin = async (ctx) => {
  return {
    name: "user-voice-public-writing",
    description: "Produce public posts and replies that the user accepts as their own voice by starting from their rough lines and editing lightly instead of composing polished drafts from scratch.",
    version: "1.1.0"
  };
};
