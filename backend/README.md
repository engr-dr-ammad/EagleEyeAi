# Eagle Eye AI - Backend (Phase 1)

Autonomous multi-agent intelligence research platform with compliance-first architecture.

## Architecture Overview

### Compliance-First Design
- **ComplianceEngine**: Mandatory enforcement layer before any research action
- **ComplianceAgent**: First-line validation gate in all workflows
- Audit logging at application and tool-access levels
- Forbidden activity detection and prevention

### Core Components

#### 1. Compliance Module (`compliance.py`)
- Authorization context validation
- Forbidden activity scanning
- Research scope enforcement
- Data retention policy enforcement
- Audit trail generation

#### 2. Agent Framework (`agents/`)
- **BaseAgent**: Abstract base for all agents
- **AgentCoordinator**: Multi-agent orchestration
- **ComplianceAgent**: First-line enforcement
- **AgentMessage**: Structured agent communication
- **ResearchContext**: Research execution context

#### 3. API Layer (`main.py`)
- FastAPI application
- `/health` - System health check
- `/research/validate` - Compliance validation
- `/research/execute` - Research execution (queued)
- `/agents/status` - Agent status monitoring
- `/compliance/audit-trail` - Audit transparency

## Setup

### Prerequisites
- Python 3.9+
- Docker & Docker Compose
- OpenAI API key

### Installation

1. Create `.env` file from template:
```bash
cp .env.example .env
# Edit .env with your configuration
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Start services:
```bash
docker-compose up -d
```

4. Run backend:
```bash
python main.py
```

API will be available at `http://localhost:8000`

## Configuration

### Environment Variables
- `OPENAI_API_KEY` - OpenAI API credentials
- `DATABASE_URL` - PostgreSQL connection
- `REDIS_URL` - Redis connection
- `NEO4J_URI` - Neo4j connection
- `REQUIRE_AUTH_CONTEXT` - Enforce authorization (default: true)
- `MAX_RETENTION_DAYS` - Data retention period (default: 90)
- `AUDIT_LOGGING` - Enable audit logs (default: true)

## Compliance Framework

### Authorization Requirements
Every research request must include:
1. **Purpose**: One of defined research purposes
2. **Requestor ID**: Authenticated user identifier
3. **Organization**: Requestor's organization
4. **Authorized Target**: Who/what is being researched
5. **Justification**: Business justification
6. **Documented Lawful Basis**: Legal foundation for research

### Forbidden Activities (Mandatory Blocks)
- Unauthorized camera or CCTV access
- Personal location tracking
- Private communications interception
- Device or account hacking
- Facial recognition for identification
- Private address collection
- Deanonymization of individuals
- Covert personal surveillance
- Access to stolen/leaked databases
- Invasive personal relationship profiling
- Unauthorized monitoring

## API Usage

### Validate Research Request
```bash
curl -X POST http://localhost:8000/research/validate \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Find professional background for John Smith",
    "authorization": {
      "purpose": "professional_background",
      "requestor_id": "user_123",
      "requestor_organization": "Acme Corp",
      "authorized_target": "John Smith",
      "justification": "Pre-employment screening",
      "documented_lawful_basis": "Employment vetting policy"
    }
  }'
```

### Check Audit Trail
```bash
curl http://localhost:8000/compliance/audit-trail
```

## Testing

Run compliance tests:
```bash
pytest tests/
```

## Phase 1 Status
✓ Compliance enforcement framework
✓ Agent base architecture
✓ FastAPI scaffolding
✓ Configuration management
✓ Docker Compose setup
✓ Audit logging system

## Next Steps (Phase 2)
- Discovery Agent (public source searches)
- Identity Verification Agent
- Professional Intelligence Agent
- Correlation Agent
- LangGraph workflow integration
