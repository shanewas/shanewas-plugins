export const plugin = async (ctx) => {
  return {
    name: "post-fix-adversarial-verification",
    description: "After shipping a code fix, re-verify the fix itself by proving the edit landed, sweeping sibling paths for the old behaviour and executing the real code path, so an incomplete or unlanded fix is caught by the next check instead of reaching users.",
    version: "1.1.0"
  };
};
