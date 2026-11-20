const { PrismaClient } = require('@prisma/client');
require('dotenv').config();

const prisma = new PrismaClient();

async function test() {
  console.log('Testing TiDB connection with DATABASE_URL:', process.env.DATABASE_URL ? 'Loaded' : 'Missing');
  const start = Date.now();
  try {
    await prisma.$connect();
    const duration = Date.now() - start;
    console.log(`DATABASE_STATUS: CONNECTED (Latency: ${duration}ms)`);
    
    const [userCount, productCount, tableCount, orderCount] = await Promise.all([
      prisma.user.count(),
      prisma.product.count(),
      prisma.table.count(),
      prisma.order.count(),
    ]);
    
    console.log('Database Stats:');
    console.log({
      Users: userCount,
      Products: productCount,
      Tables: tableCount,
      Orders: orderCount
    });
  } catch (err) {
    console.error('DATABASE_STATUS: ERROR -', err.message);
  } finally {
    await prisma.$disconnect();
  }
}

test();
