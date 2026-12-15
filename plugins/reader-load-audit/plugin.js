export const plugin = async (ctx) => {
  return {
    name: "reader-load-audit",
    description: "Audits a finished draft for reader mental load before publishing — outcome-first structure, first-touch term explanations, flat difficulty curve, concrete numbers over adjectives, no echo ending. Use on any public or explanatory draft (Qiita/Zenn/dev.to/blog posts, tutorials.",
    version: "1.1.0"
  };
};
