export const plugin = async (ctx) => {
  return {
    name: "coding-token-pool-preflight",
    description: "Verify the designated coding agent binary, model and token pool before launching delegated coding work so the work never runs on the wrong provider quota or a pay as you go key.",
    version: "1.1.0"
  };
};
