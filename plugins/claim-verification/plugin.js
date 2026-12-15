export const plugin = async (ctx) => {
  return {
    name: "claim-verification",
    description: "Verify factual claims before stating them — job status, server state, tool results. Auto-triggers on checkable claims.",
    version: "1.1.0"
  };
};
