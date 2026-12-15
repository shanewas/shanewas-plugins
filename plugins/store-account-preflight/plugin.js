export const plugin = async (ctx) => {
  return {
    name: "store-account-preflight",
    description: "Verify the signed in store account and publisher match the account designated for a release before any enrollment, creation or upload in a developer store console.",
    version: "1.1.0"
  };
};
