const { PrismaClient } = require('@prisma/client');
const prisma = new PrismaClient();
async function main() {
  await prisma.$executeRawUnsafe('DROP TABLE users;');
  console.log('users table dropped');
}
main().catch(console.error).finally(() => prisma.$disconnect());