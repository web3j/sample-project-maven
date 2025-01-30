# Stage 1: Build
FROM node:16 AS builder

# Set working directory
WORKDIR /app

# Copy package.json and install dependencies
COPY package*.json ./
RUN npm install

# Copy application source code
COPY . .

# Build the application
RUN npm run build

# Stage 2: Production
FROM node:16-alpine AS production

# Set working directory
WORKDIR /app

# Copy only the built application from the builder stage
COPY --from=builder /app/dist ./dist
COPY package*.json ./

# Install production dependencies
RUN npm install --only=production

# Expose the port
EXPOSE 3000

# Start the application
CMD ["node", "dist/index.js"]
