# ==============================================================================
# Enterprise Production Dockerfile for VECO AI Grid Monitor
# Multi-Stage / Lightweight Node.js Alpine Container
# ==============================================================================

# Stage 1: Dependency Installation
FROM node:20-alpine AS dependencies
WORKDIR /usr/src/app

# Install dependencies using clean install for deterministic production builds
COPY package*.json ./
RUN npm ci --only=production && npm cache clean --force

# Stage 2: Final Production Runner
FROM node:20-alpine AS runner
WORKDIR /usr/src/app

# Set container environment variables
ENV NODE_ENV=production \
    PORT=3000

# Copy node_modules from dependencies stage
COPY --from=dependencies /usr/src/app/node_modules ./node_modules
COPY package*.json ./

# Copy application source code and public assets
COPY server.js ./
COPY public ./public

# Enterprise Security: Run container as non-root user
USER node

# Expose internal application port
EXPOSE 3000

# Health check to ensure zero-downtime orchestration & container monitoring
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD wget --no-verbose --tries=1 --spider http://localhost:3000/api/health || exit 1

# Start the Node.js application
CMD ["node", "server.js"]
