# Getting Started with Eagle Eye AI

## Quick Start (5 minutes)

### Prerequisites
- Docker & Docker Compose
- Git
- OpenAI API key (for LLM features)

### Local Development

```bash
# 1. Clone repository
git clone https://github.com/engr-dr-ammad/EagleEyeAi.git
cd EagleEyeAi

# 2. Set up environment
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local

# 3. Edit .env with your OpenAI API key
nano backend/.env

# 4. Start services
docker-compose up -d

# 5. Access dashboard
# Backend:  http://localhost:8000
# Frontend: http://localhost:3000
# API Docs: http://localhost:8000/docs
```

**Done!** Dashboard is now running at `http://localhost:3000`

---

## Setup Guides

### Option 1: Docker Compose (Recommended)

Easiest way to run everything locally:

```bash
docker-compose up -d
```

Services:
- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Neo4j Dashboard**: http://localhost:7474
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

### Option 2: Manual Setup

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your settings

# Start services (PostgreSQL, Redis, Neo4j must be running)
docker-compose up postgres redis neo4j -d

# Run backend
python main.py
```

#### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env.local
# NEXT_PUBLIC_API_URL=http://localhost:8000

# Start development server
npm run dev
```

### Option 3: Production Deployment

```bash
# Using production docker-compose
docker-compose -f docker-compose.prod.yml up -d

# With environment variables
export DB_PASSWORD=your_secure_password
export NEO4J_PASSWORD=your_neo4j_password
export OPENAI_API_KEY=your_openai_key
docker-compose -f docker-compose.prod.yml up -d
```

---

## Configuration

### Backend Environment Variables

```env
# OpenAI
OPENAI_API_KEY=sk-...

# Database
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/eagleeye_db
REDIS_URL=redis://localhost:6379/0
NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=password

# API
API_HOST=0.0.0.0
API_PORT=8000
ENVIRONMENT=development
LOG_LEVEL=INFO

# Compliance
REQUIRE_AUTH_CONTEXT=true
MAX_RETENTION_DAYS=90
AUDIT_LOGGING=true
```

### Frontend Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## Usage

### 1. Access Dashboard

Open `http://localhost:3000` in your browser

### 2. Create Authorization Context

Fill in the Command Centre form:
- **Purpose**: Select research type (professional, business, etc.)
- **Requestor ID**: Your identifier
- **Organization**: Your organization
- **Justification**: Why this research
- **Lawful Basis**: Legal foundation

### 3. Enter Research Query

Type name or organization to research

### 4. Select Workflow

- **Professional**: 6-stage comprehensive analysis
- **Business**: 3-stage business intelligence
- **Quick**: 2-stage lightweight search

### 5. Execute Research

Click "EXECUTE RESEARCH" and monitor progress

### 6. View Results

- **Results Tab**: Phase-by-phase findings
- **Network Tab**: Relationship visualization
- **Timeline Tab**: Chronological events
- **Evidence Tab**: Source aggregation

### 7. Generate Report

Click "DOWNLOAD REPORT" and select format:
- JSON (complete data)
- CSV (spreadsheet)
- TXT (readable)

---

## API Usage

### Example Request

```bash
curl -X POST http://localhost:8000/research/professional \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Jane Smith",
    "authorization": {
      "purpose": "professional_background",
      "requestor_id": "user_123",
      "requestor_organization": "Acme Corp",
      "authorized_target": "Jane Smith",
      "justification": "Pre-employment screening",
      "documented_lawful_basis": "Company vetting policy"
    }
  }'
```

### API Documentation

Swagger docs available at: `http://localhost:8000/docs`

---

## Voice Commands

Say these commands to the microphone:

- **"Search for [name]"** → Searches for person
- **"Professional research"** → Selects workflow
- **"Execute research"** → Starts analysis
- **"Status"** → Reports current status
- **"Clear history"** → Clears results

---

## Troubleshooting

### Backend not starting

```bash
# Check Docker containers
docker-compose ps

# View logs
docker-compose logs backend

# Verify database connection
docker-compose exec postgres pg_isready
```

### Frontend not loading

```bash
# Check frontend logs
docker-compose logs frontend

# Verify backend is accessible
curl http://localhost:8000/health
```

### No data showing in dashboard

1. Verify backend is running: `http://localhost:8000/health`
2. Check browser console for errors
3. Ensure research execution succeeded

### Database issues

```bash
# Reset database
docker-compose down -v
docker-compose up postgres -d
```

---

## Development

### Project Structure

```
EagleEyeAi/
├── backend/              # FastAPI application
│   ├── agents/          # Intelligent agents
│   ├── compliance.py    # Legal enforcement
│   ├── main.py          # API endpoints
│   └── Dockerfile       # Backend container
├── frontend/            # Next.js dashboard
│   ├── components/      # UI components
│   ├── pages/          # Routes
│   └── Dockerfile      # Frontend container
├── docker-compose.yml  # Development setup
└── .github/workflows/  # CI/CD pipelines
```

### Running Tests

```bash
cd backend
pip install pytest pytest-asyncio
pytest tests/ -v
```

### Code Style

```bash
# Frontend
cd frontend
npm run lint

# Backend (using Black)
black backend/
```

---

## Deployment

### GitHub Actions CI/CD

Automated testing on every push:
- Python backend tests
- Frontend lint and build

### Deploy to Production

```bash
# Using Docker Compose (production)
docker-compose -f docker-compose.prod.yml up -d

# Or with environment variables
export OPENAI_API_KEY=your_key
export DB_PASSWORD=secure_password
docker-compose -f docker-compose.prod.yml up -d
```

### Deploy to Render

```bash
# Create Render account
# Connect GitHub repository
# Set environment variables
# Deploy button will trigger CI/CD
```

### Deploy to Heroku

```bash
# Install Heroku CLI
heroku login
heroku create eagle-eye-ai
git push heroku main
```

---

## Support

### Documentation

- [Backend Documentation](backend/README.md)
- [Phase 1: Backend](PHASE1.md)
- [Phase 2: Agents](PHASE2.md)
- [Phase 3: Dashboard](PHASE3.md)
- [Phase 4: Advanced](PHASE4.md)

### Common Issues

**Q: "Connection refused" error**
A: Ensure all Docker containers are running: `docker-compose ps`

**Q: "No such file or directory" for .env**
A: Copy .env.example: `cp backend/.env.example backend/.env`

**Q: Voice commands not working**
A: Requires HTTPS or localhost, check browser permissions

**Q: Report generation fails**
A: Ensure research was executed successfully first

### Getting Help

1. Check [GitHub Issues](https://github.com/engr-dr-ammad/EagleEyeAi/issues)
2. Review [PHASE documentation](.)
3. Check Docker logs: `docker-compose logs -f`
4. Read API docs: `http://localhost:8000/docs`

---

## Next Steps

1. **Explore Dashboard**: Try different research workflows
2. **Test Voice Commands**: Try hands-free commands
3. **Generate Reports**: Export research as JSON/CSV/TXT
4. **Create Workspaces**: Set up team collaboration
5. **Review Results**: Analyze discoveries, timelines, relationships

---

## Security Notes

✅ **Never commit .env files** (they're in .gitignore)
✅ **Change default passwords** in production
✅ **Use HTTPS** for production deployments
✅ **Keep OpenAI key secure**
✅ **Enable database backups**
✅ **Monitor audit trails**

---

## Contributing

Interested in contributing? See [CONTRIBUTING.md](CONTRIBUTING.md)

---

**Happy researching with Eagle Eye AI!** 🦅

