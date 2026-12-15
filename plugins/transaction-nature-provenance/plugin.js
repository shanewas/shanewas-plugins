export const plugin = async (ctx) => {
  return {
    name: "transaction-nature-provenance",
    description: "Trace a bank credit, tracker column or other money record to its source before naming it income, a refund, a transfer, a loan or a cost, and keep it unknown until the source settles it.",
    version: "1.1.0"
  };
};
