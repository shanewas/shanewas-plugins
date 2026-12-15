export const plugin = async (ctx) => {
  return {
    name: "pr-content-verification-gate",
    description: "Verify every claim, table cell and template checklist item in a pull request title and description against its named source before posting or updating it.",
    version: "1.1.0"
  };
};
