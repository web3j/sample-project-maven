# Stage 1: Build
FROM node:16 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Stage 2: Distroless Image
FROM gcr.io/distroless/nodejs:16
WORKDIR /app
COPY --from=builder /app .
CMD ["index.js"]
