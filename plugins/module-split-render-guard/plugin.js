export const plugin = async (ctx) => {
  return {
    name: "module-split-render-guard",
    description: "Guard a split or extraction of a large code file with name resolution and render path checks before deploying, so missing imports that syntax checks and unit suites miss never reach production.",
    version: "1.1.0"
  };
};
