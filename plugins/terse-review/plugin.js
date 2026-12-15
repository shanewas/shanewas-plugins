export const plugin = async (ctx) => {
  return {
    name: "terse-review",
    description: "Use when reviewing a diff, branch, file, or directory and you want terse one-line findings grouped by severity with a confidence floor of 80. Triggers on '/terse-review', 'review this code', 'audit this file', 'review the diff', 'code review', or any request to review code.",
    version: "1.1.0"
  };
};
