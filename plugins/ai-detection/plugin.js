export const plugin = async (ctx) => {
  return {
    name: "ai-detection",
    description: "Detect AI-generated text via perplexity, burstiness, stylometric features.",
    version: "1.1.0"
  };
};
