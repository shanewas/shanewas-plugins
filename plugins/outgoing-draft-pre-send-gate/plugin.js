export const plugin = async (ctx) => {
  return {
    name: "outgoing-draft-pre-send-gate",
    description: "Gate private Messenger, mail and chat drafts through send authorization, fact, attribution and anti-slop checks before they are sent or shown as ready.",
    version: "1.1.0"
  };
};
