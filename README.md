# Eagle Eye AI

Autonomous Intelligence and Research System - Multi-Agent Platform for Authorized Public Research

**Status**: Phase 3 - Intelligence Dashboard ✓ (Phases 1-3 Complete)

## Overview

Eagle Eye AI is an advanced autonomous intelligence platform that:
- Discovers and processes information from multiple authorised public sources
- Correlates and verifies findings across independent sources
- Builds evidence-based intelligence with transparent audit trails
- Operates within strict legal, ethical and privacy boundaries
- Provides a futuristic command-centre interface for intelligence research

**Key Principle**: All operations are legally compliant, ethically sound, and require documented authorization.

## Project Structure

```
EagleEyeAi/
├── backend/                 # Phase 1: Python FastAPI backend
│   ├── compliance.py       # Mandatory compliance enforcement engine
│   ├── config.py           # Configuration management
│   ├── main.py             # FastAPI application
│   ├── agents/             # Multi-agent framework
│   │   ├── base.py         # Base agent classes
│   │   ├── compliance_agent.py  # Compliance enforcement agent
│   ├── tests/              # Test suite
│   └── requirements.txt     # Python dependencies
├── frontend/               # Phase 3: Next.js dashboard
├── docs/                   # Documentation
├── docker-compose.yml      # Development environment
└── README.md              # This file
```

## Phase 1: Backend Foundation ✓

### Completed
- **Compliance Engine**: Mandatory enforcement of legal/privacy boundaries
- **Agent Framework**: Base architecture for multi-agent coordination
- **API Layer**: FastAPI with compliance validation
- **Audit System**: Transparent logging of all research actions
- **Configuration**: Environment-based settings with security defaults
- **Database Setup**: Docker Compose with PostgreSQL, Redis, Neo4j

### Key Features
✓ Authorization context validation  
✓ Forbidden activity detection  
✓ Research scope enforcement  
✓ Data retention policies  
✓ Comprehensive audit trails  
✓ Compliance-first architecture  

## Quick Start

### Prerequisites
- Python 3.9+
- Docker & Docker Compose
- OpenAI API key (for Phase 2+)

### Setup

1. **Environment Configuration**
```bash
cd backend
cp .env.example .env
# Edit .env with your OpenAI API key and database credentials
```

2. **Start Services**
```bash
docker-compose up -d
```

Verify services:
```bash
docker-compose ps
```

3. **Install Dependencies & Run**
```bash
pip install -r backend/requirements.txt
cd backend
python main.py
```

API available at: `http://localhost:8000`

## Compliance Framework

### Authorization Requirements
All research requests must include:
- **Purpose**: Professional background, business intelligence, due diligence, etc.
- **Requestor**: Authenticated user and organization
- **Target**: Who/what is being researched
- **Justification**: Business reason
- **Lawful Basis**: Legal foundation

### Forbidden Activities (Hard Blocks)
❌ Unauthorized camera/CCTV access  
❌ Personal location tracking  
❌ Private communications interception  
❌ Device or account hacking  
❌ Facial recognition for ID  
❌ Private contact information collection  
❌ Deanonymization  
❌ Covert surveillance  
❌ Stolen/leaked data access  
❌ Invasive personal profiling  
❌ Unauthorized monitoring  

## API Endpoints

### Health & Status
- `GET /health` - System health check
- `GET /agents/status` - Agent registry status

### Research
- `POST /research/validate` - Compliance validation gate
- `POST /research/execute` - Research execution (queued)

### Compliance
- `GET /compliance/audit-trail` - Audit transparency
- `GET /` - API root with documentation

## Development

### Running Tests
```bash
cd backend
pytest tests/ -v
```

### Project Structure Notes
- **Compliance**: Enforced at application entry points and tool-access levels
- **Agents**: Modular, composable, with strict input validation
- **Audit Trail**: Complete transparency of all operations
- **Configuration**: Environment-driven, security defaults enabled

## Project Status

### Phase 1: Backend Foundation ✓ COMPLETE
- Compliance Engine (11 forbidden activities, authorization validation)
- Multi-agent framework (BaseAgent, AgentCoordinator)
- FastAPI with compliance gates
- Comprehensive audit trails
- PostgreSQL, Redis, Neo4j setup

### Phase 2: Core Agents ✓ COMPLETE
- **DiscoveryAgent**: Multi-source public search (Google, LinkedIn, News, etc.)
- **IdentityAgent**: Name disambiguation with confidence scoring
- **ProfessionalAgent**: Career analysis and expertise mapping
- **CorrelationAgent**: Relationship and network graph building
- **TimelineAgent**: Chronological event construction (8 types)
- **3 Workflow Types**: Professional, Business Intelligence, Quick Search

### Phase 3: Intelligence Dashboard ✓ COMPLETE
- **Command Centre**: Query input, workflow selection, auth config
- **Results Panel**: Phase-by-phase result visualization
- **Network Graph**: Relationship visualization and metrics
- **Timeline View**: 15+ year event history with milestones
- **Evidence Explorer**: Unified evidence aggregation
- **Status Bar**: Real-time system monitoring
- **Dark-mode theme**: Neon glow effects, terminal styling

### Phase 4: Advanced Features (Upcoming)
- Cytoscape.js interactive graph visualization
- Voice command interface
- Real-time WebSocket updates
- Report generation (PDF, JSON, CSV)
- Neo4j advanced queries
- Multi-workspace collaboration

## Documentation

- **[Phase 1: Backend](backend/README.md)** - Backend architecture, compliance, API endpoints
- **[Phase 2: Agents](PHASE2.md)** - Core agents, workflows, orchestration
- **[Phase 3: Dashboard](PHASE3.md)** - Frontend, UI components, state management
- **[Compliance Framework](backend/compliance.py)** - Detailed compliance rules
- **[Agent Architecture](backend/agents/base.py)** - Base agent design patterns

## Security & Legal

This system is built to operate within strict legal boundaries:
- All research must be authorized
- No unauthorized surveillance or hacking
- No access to private communications or data
- No facial recognition for identification
- Full audit trails for transparency
- Data retention limits enforced
- Privacy-by-design approach

## Development

Built with:
- **Backend**: Python 3.9+, FastAPI, LangGraph
- **Databases**: PostgreSQL, Redis, Neo4j
- **Frontend**: Next.js, TypeScript, React Flow (Phase 3)
- **Deployment**: Docker, Render (workflow orchestration)

## Status & Next Steps

✅ **Phase 1 Complete**: Backend foundation with compliance enforcement  
✅ **Phase 2 Complete**: 6 core agents + 3 workflow types  
✅ **Phase 3 Complete**: Full intelligence dashboard with visualization  
⏳ **Phase 4 Next**: Voice commands, Cytoscape visualization, report export

---

**Eagle Eye AI** - Autonomous Intelligence Platform for Authorized Research
Built with legal compliance, ethical foundations, and transparency at every layer.
