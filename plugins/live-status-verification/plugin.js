export const plugin = async (ctx) => {
  return {
    name: "live-status-verification",
    description: "Verify the current live state of an alarm, sync, message, job or open item from its source in this turn before stating it as fact instead of repeating a summary or an earlier turn.",
    version: "1.1.0"
  };
};
