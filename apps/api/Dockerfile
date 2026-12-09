FROM node:22-alpine AS base
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY prisma ./prisma
RUN npm run prisma:generate
COPY tsconfig.json tsconfig.build.json ./
COPY openapi.yaml ./
COPY src ./src
RUN npm run build
EXPOSE 4000
CMD ["sh","-c","npx prisma db push && node dist/server.js"]
