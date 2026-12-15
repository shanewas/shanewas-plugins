export const plugin = async (ctx) => {
  return {
    name: "plan-gate",
    description: "Pre-flight quality gate and review audit for technical implementation plans (/plan). Run before presenting any plan to the user to guarantee 10/10 scores on Scope Discipline, Security Fundamentals, Hermetic Testing, Design Simplicity, and Specification Quality on the first.",
    version: "1.1.0"
  };
};
