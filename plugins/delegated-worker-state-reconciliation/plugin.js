export const plugin = async (ctx) => {
  return {
    name: "delegated-worker-state-reconciliation",
    description: "Reconcile the real state of work left by a delegated or background worker that crashed, timed out or reported inaccurately, by checking the tree, commits and deploy heads before reporting status or rerunning anything.",
    version: "1.1.0"
  };
};
