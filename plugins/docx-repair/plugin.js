export const plugin = async (ctx) => {
  return {
    name: "docx-repair",
    description: "Fix corrupted .docx files that won't open in Word — unpack, repair XML.",
    version: "1.1.0"
  };
};
