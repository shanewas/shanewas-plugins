export const plugin = async (ctx) => {
  return {
    name: "autonomous-execution-permission-preflight",
    description: "Check that the scheduled, delegated or relaunched executor itself holds the approvals and sign in the work needs, and use the designated device, browser or network route before launching autonomous work or declaring a device or service unavailable.",
    version: "1.1.0"
  };
};
