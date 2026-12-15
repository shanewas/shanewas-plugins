export const plugin = async (ctx) => {
  return {
    name: "work-repo-personal-artifact-gate",
    description: "Keep personal URLs, accounts and paths out of work or third party repositories by vendoring needed tools in repo and scanning the diff and the branch history before any push or pull request.",
    version: "1.1.0"
  };
};
