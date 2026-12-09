import app from './app';import {env} from './config';import {prisma} from './db';
const server=app.listen(env.PORT,'0.0.0.0',()=>console.log(`PeopleCore API listening on ${env.PORT}`));
async function shutdown(){server.close();await prisma.$disconnect();process.exit(0);}
process.on('SIGTERM',shutdown);process.on('SIGINT',shutdown);
