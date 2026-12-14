# Deployment Guide - Eagle Eye AI

Complete guide for deploying Eagle Eye AI to production environments.

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Deployment](#local-deployment)
3. [Docker Deployment](#docker-deployment)
4. [Cloud Platforms](#cloud-platforms)
5. [Scaling](#scaling)
6. [Monitoring](#monitoring)
7. [Backup & Recovery](#backup--recovery)

---

## Prerequisites

- Docker & Docker Compose
- SSL certificates (for production)
- Domain name (for production)
- OpenAI API key
- Minimum 2GB RAM, 10GB disk space

---

## Local Deployment

### Development

```bash
# Clone and setup
git clone https://github.com/engr-dr-ammad/EagleEyeAi.git
cd EagleEyeAi

# Start services
docker-compose up -d

# Access
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Staging

```bash
# Production-like but on local machine
docker-compose -f docker-compose.prod.yml up -d

# With environment file
export ENVIRONMENT=staging
docker-compose -f docker-compose.prod.yml up -d
```

---

## Docker Deployment

### Build Images

```bash
# Build backend
docker build -t eagle-eye-backend:latest ./backend

# Build frontend
docker build -t eagle-eye-frontend:latest ./frontend

# Or with Docker Compose
docker-compose build
```

### Push to Registry

```bash
# Docker Hub
docker tag eagle-eye-backend:latest username/eagle-eye-backend:latest
docker push username/eagle-eye-backend:latest

docker tag eagle-eye-frontend:latest username/eagle-eye-frontend:latest
docker push username/eagle-eye-frontend:latest
```

### Run Containers

```bash
# Production setup
docker-compose -f docker-compose.prod.yml up -d

# Check status
docker-compose ps
docker-compose logs -f backend
```

---

## Cloud Platforms

### Render

#### Step 1: Connect GitHub

```bash
1. Go to https://render.com
2. Create account
3. Connect GitHub repository
4. Grant access
```

#### Step 2: Create Services

**Backend Service:**
```
Name: eagle-eye-backend
Environment: Docker
Build Command: docker build -t backend ./backend
Start Command: uvicorn main:app --host 0.0.0.0
Env Variables:
  - DATABASE_URL: (from Render Postgres)
  - OPENAI_API_KEY: (your key)
  - ENVIRONMENT: production
```

**Frontend Service:**
```
Name: eagle-eye-frontend
Environment: Node
Build Command: npm install && npm run build
Start Command: npm run start
Env Variables:
  - NEXT_PUBLIC_API_URL: (backend URL)
```

**Database Service:**
```
Name: eagle-eye-postgres
Type: PostgreSQL
Region: (choose your region)
```

#### Step 3: Deploy

```bash
# Push to GitHub
git push origin main

# Render automatically deploys on push
# Monitor logs: Dashboard → eagle-eye-backend → Logs
```

### Heroku

#### Step 1: Install Heroku CLI

```bash
curl https://cli-assets.heroku.com/install.sh | sh
heroku login
```

#### Step 2: Create Apps

```bash
# Create apps
heroku create eagle-eye-backend
heroku create eagle-eye-frontend

# Add buildpacks
heroku buildpacks:add heroku/python --app eagle-eye-backend
heroku buildpacks:add heroku/nodejs --app eagle-eye-frontend
```

#### Step 3: Configure

```bash
# Set environment variables
heroku config:set OPENAI_API_KEY=sk-... --app eagle-eye-backend
heroku config:set ENVIRONMENT=production --app eagle-eye-backend

# Add Postgres
heroku addons:create heroku-postgresql:standard-0 --app eagle-eye-backend

# Add Redis
heroku addons:create heroku-redis:premium-0 --app eagle-eye-backend
```

#### Step 4: Deploy

```bash
# Deploy backend
git subtree push --prefix backend heroku main

# Deploy frontend
git subtree push --prefix frontend heroku-frontend main

# View logs
heroku logs -t --app eagle-eye-backend
```

### AWS (Elastic Container Service)

#### Step 1: Create ECR Repositories

```bash
aws ecr create-repository --repository-name eagle-eye-backend
aws ecr create-repository --repository-name eagle-eye-frontend
```

#### Step 2: Push Images

```bash
# Get login token
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin 123456789.dkr.ecr.us-east-1.amazonaws.com

# Push backend
docker tag eagle-eye-backend:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/eagle-eye-backend:latest
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/eagle-eye-backend:latest

# Push frontend
docker tag eagle-eye-frontend:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/eagle-eye-frontend:latest
docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/eagle-eye-frontend:latest
```

#### Step 3: Create ECS Cluster

```bash
aws ecs create-cluster --cluster-name eagle-eye-cluster

# Create task definitions (backend, frontend, postgres, redis, neo4j)
# Use AWS Console or CLI

# Create services
aws ecs create-service --cluster eagle-eye-cluster \
  --service-name backend \
  --task-definition eagle-eye-backend:1 \
  --desired-count 2
```

### DigitalOcean App Platform

#### Step 1: Connect GitHub

```
1. Go to DigitalOcean → Apps → Create App
2. Select GitHub repository
3. Authorize and select branch
```

#### Step 2: Configure Services

```yaml
services:
- name: backend
  source_dir: backend
  build_command: pip install -r requirements.txt
  environment_slug: python
  envs:
    - key: OPENAI_API_KEY
      value: ${OPENAI_API_KEY}

- name: frontend
  source_dir: frontend
  build_command: npm install && npm run build
  environment_slug: node-js
  envs:
    - key: NEXT_PUBLIC_API_URL
      value: https://api.example.com

databases:
- name: postgres
  engine: PG
  version: 14

static_sites:
- name: frontend
  source_dir: frontend/.next
```

#### Step 3: Deploy

```bash
# Push to GitHub
git push origin main

# DigitalOcean auto-deploys
```

---

## Scaling

### Horizontal Scaling

```bash
# Scale backend replicas
docker-compose up -d --scale backend=3

# With Kubernetes (helm chart)
helm install eagle-eye ./helm \
  --set backend.replicas=3 \
  --set frontend.replicas=2
```

### Load Balancing

Using Nginx:

```nginx
upstream backend {
    server backend1:8000;
    server backend2:8000;
    server backend3:8000;
}

location /api/ {
    proxy_pass http://backend;
}
```

### Database Optimization

```sql
-- PostgreSQL indexes
CREATE INDEX idx_workflow_status ON workflows(status);
CREATE INDEX idx_research_created ON research_results(created_at);

-- Redis caching
SET cache:workflow:{id} {json_data} EX 3600
```

---

## Monitoring

### Health Checks

```bash
# Check backend
curl http://localhost:8000/health

# Check frontend
curl http://localhost:3000/

# Check database
docker-compose exec postgres pg_isready
```

### Logging

```bash
# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Export logs
docker-compose logs backend > backend.log
```

### Metrics Collection

```bash
# Using Prometheus
docker run -d -p 9090:9090 \
  -v prometheus.yml:/etc/prometheus/prometheus.yml \
  prom/prometheus

# Using Grafana
docker run -d -p 3001:3000 \
  -e GF_SECURITY_ADMIN_PASSWORD=admin \
  grafana/grafana
```

---

## Backup & Recovery

### Database Backup

```bash
# PostgreSQL backup
docker-compose exec postgres pg_dump -U eagleeye eagleeye_db > backup.sql

# PostgreSQL restore
docker-compose exec -T postgres psql -U eagleeye eagleeye_db < backup.sql

# Automated daily backups
0 2 * * * docker-compose exec postgres pg_dump -U eagleeye eagleeye_db > /backups/db-$(date +\%Y\%m\%d).sql
```

### Neo4j Backup

```bash
# Create backup
docker-compose exec neo4j neo4j-admin database backup --to-path=/backups neo4j

# Restore backup
docker-compose exec neo4j neo4j-admin database restore --from-path=/backups neo4j
```

### Redis Backup

```bash
# Redis RDB backup
docker-compose exec redis redis-cli BGSAVE

# Copy backup
docker-compose exec redis cat /data/dump.rdb > redis-backup.rdb
```

---

## SSL/TLS Configuration

### Let's Encrypt (Certbot)

```bash
# Generate certificate
certbot certonly --standalone -d example.com

# Copy to nginx folder
cp /etc/letsencrypt/live/example.com/fullchain.pem ./ssl/cert.pem
cp /etc/letsencrypt/live/example.com/privkey.pem ./ssl/key.pem

# Start with docker-compose
docker-compose up -d
```

### Auto-renewal

```bash
# Certbot renewal
0 3 * * * certbot renew --quiet

# Copy renewed certificates
0 4 * * * cp /etc/letsencrypt/live/example.com/fullchain.pem /path/to/ssl/cert.pem && docker-compose restart nginx
```

---

## Environment Configuration

### Production Environment

```env
# Deployment
ENVIRONMENT=production
LOG_LEVEL=INFO

# Security
REQUIRE_AUTH_CONTEXT=true
AUDIT_LOGGING=true
MAX_RETENTION_DAYS=90

# Database
DATABASE_URL=postgresql+asyncpg://user:pass@postgres:5432/eagleeye_db
REDIS_URL=redis://:password@redis:6379/0
NEO4J_URI=bolt://neo4j:7687
NEO4J_PASSWORD=secure_password

# API
API_HOST=0.0.0.0
API_PORT=8000
OPENAI_API_KEY=sk-...

# Workspace
WORKSPACE_MAX_CONCURRENT_RESEARCH=5
WORKSPACE_MAX_RETENTION_DAYS=90
```

---

## Troubleshooting

### Services won't start

```bash
# Check logs
docker-compose logs -f

# Check port conflicts
netstat -tlnp | grep LISTEN

# Stop and clean
docker-compose down -v
docker-compose up -d
```

### Database connection issues

```bash
# Test connection
docker-compose exec postgres psql -U eagleeye -d eagleeye_db -c "SELECT 1"

# Reset database
docker-compose exec postgres dropdb -U eagleeye eagleeye_db
docker-compose exec postgres createdb -U eagleeye eagleeye_db
```

### High memory usage

```bash
# Monitor memory
docker stats

# Limit container memory
# In docker-compose.yml:
services:
  backend:
    mem_limit: 1g
    memswap_limit: 2g
```

---

## Support

For deployment issues:

1. Check [GETTING_STARTED.md](GETTING_STARTED.md)
2. Review [docker-compose logs](docker-compose)
3. Check [GitHub Issues](https://github.com/engr-dr-ammad/EagleEyeAi/issues)
4. Read platform-specific docs (Render, Heroku, AWS, etc.)

---

**Happy deploying!** 🚀

