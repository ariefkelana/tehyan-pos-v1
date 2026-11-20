const { PrismaClient } = require('@prisma/client');
const prisma = new PrismaClient();
async function test() {
  const p = await prisma.product.findFirst();
  const t = await prisma.table.findFirst();
  console.log("Using product", p.id, "and table", t.id);
  
  const orderItems = [{
    productId: p.id,
    quantity: 1,
    unitPrice: 6000,
    subtotal: 6000,
    notes: null,
    modifiers: null
  }];
  
  try {
      const order = await prisma.$transaction(async (tx) => {
        const newOrder = await tx.order.create({
          data: {
            orderNumber: "ORD-TEST-1234",
            tableId: t.id,
            totalAmount: 6000,
            notes: null,
            customerWa: "08213123213",
            items: { create: orderItems }
          }
        });
        return newOrder;
      });
      console.log("Success", order);
  } catch(e) {
      console.error("Prisma error", e);
  }
}
test().catch(console.error).finally(() => prisma.$disconnect());