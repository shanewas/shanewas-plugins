export const plugin = async (ctx) => {
  return {
    name: "checks-that-can-fail",
    description: "Design every verification check and regression test so it can fail, by proving it fails on bad input and asserting exact values, so a passing check means the guarded thing actually works.",
    version: "1.1.0"
  };
};
