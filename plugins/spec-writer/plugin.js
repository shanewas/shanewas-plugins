export const plugin = async (ctx) => {
  return {
    name: "spec-writer",
    description: "Convert vague requirements into structured technical specs (functional, non-functional, data models, API contracts, edge cases, acceptance criteria), or write a program spec / プログラム仕様書 from existing code in a house template with status, drift and review passes.",
    version: "1.1.0"
  };
};
