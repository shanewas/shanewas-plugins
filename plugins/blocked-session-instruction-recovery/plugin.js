export const plugin = async (ctx) => {
  return {
    name: "blocked-session-instruction-recovery",
    description: "Recover every user instruction dropped during a platform block or nonsense refusal episode by inventorying, verifying and resuming each one when the session returns, so the user never has to repeat work.",
    version: "1.1.0"
  };
};
