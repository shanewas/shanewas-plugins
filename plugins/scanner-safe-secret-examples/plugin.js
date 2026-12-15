export const plugin = async (ctx) => {
  return {
    name: "scanner-safe-secret-examples",
    description: "Write test fixtures, notes and documentation about tokens and passwords in shapes that secret scanners cannot mistake for real credentials, so pushes and memory syncs are not blocked by fake examples.",
    version: "1.1.0"
  };
};
