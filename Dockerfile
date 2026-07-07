# ============================================
# Stage 1: Build frontend
# ============================================
FROM node:20-alpine AS frontend-builder

WORKDIR /app/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ .
RUN npm run build

# ============================================
# Stage 2: Backend + serve frontend
# ============================================
FROM python:3.11-slim

WORKDIR /app

# Copy backend code
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ .

# Copy built frontend from stage 1
COPY --from=frontend-builder /app/frontend/dist /app/frontend/dist

# Expose the port Render provides
EXPOSE 8000

# Start uvicorn with Render's PORT env var
CMD uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8000}
