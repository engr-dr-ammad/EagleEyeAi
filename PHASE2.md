# Eagle Eye AI - Phase 2: Core Agents & Workflows

Autonomous multi-agent intelligence system with workflow orchestration.

## Phase 2 Components

### Core Agents

#### 1. **ComplianceAgent** (Mandatory Gatekeeper)
- Enforces legal and privacy boundaries
- Validates authorization context
- Detects forbidden activities (11 categories)
- Enforces research scope
- Runs FIRST on all workflows

#### 2. **DiscoveryAgent**
- Searches across public information sources
- Supported sources:
  - Google Search (public results)
  - LinkedIn (public profiles)
  - News APIs
  - Company registries
  - Academic publications
  - Patent databases
- Returns ranked, deduplicated results
- Implements mock search responses (ready for real API integration)

#### 3. **IdentityAgent**
- Distinguishes between individuals with similar names
- Uses professional identifiers for verification:
  - LinkedIn URLs
  - Email domains
  - Credentials and certifications
  - Employment history consistency
  - Geographic patterns
  - Education history
- Provides confidence scores
- Flags ambiguous identities requiring manual disambiguation

#### 4. **ProfessionalAgent**
- Analyzes public professional profiles
- Extracts:
  - Employment history and career progression
  - Education and credentials
  - Skills and expertise
  - Certifications and licenses
  - Publications and speaking engagements
  - Patents and innovations
  - Social media presence
- Determines career stage (junior → executive)
- Assesses professional stability and reputation

#### 5. **CorrelationAgent**
- Identifies relationships between entities
- Maps:
  - Professional relationships and connections
  - Business affiliations and partnerships
  - Co-authored publications
  - Shared organizations
  - Temporal correlations
  - Indirect connections
- Builds network graphs
- Calculates network metrics (density, centrality)
- Ranks relationships by strength (0-1 confidence)

#### 6. **TimelineAgent**
- Constructs chronological records of professional events
- Tracks:
  - Employment positions and transitions
  - Education milestones
  - Published work
  - Patents and innovations
  - Awards and recognitions
  - Public appearances and news
  - Certifications and credentials
  - Project involvement
- Identifies gaps and inconsistencies
- Detects milestones and career transitions

### Research Workflows

#### Professional Background Research
**Endpoint**: `POST /research/professional`

Workflow sequence:
1. **Compliance** - Authorization & legal boundary validation
2. **Discovery** - Multi-source public information search
3. **Identity** - Name disambiguation & verification
4. **Professional** - Profile analysis & career assessment
5. **Timeline** - Chronological event construction
6. **Correlation** - Relationship & network mapping

**Use Cases**:
- Pre-employment screening
- Due diligence on individuals
- Professional background verification
- Talent research

**Returns**: Complete intelligence report with all 6 phases

#### Business Intelligence
**Endpoint**: `POST /research/business-intelligence`

Workflow sequence:
1. **Compliance** - Authorization validation
2. **Discovery** - Company/business information search
3. **Correlation** - Relationship mapping for organizations

**Use Cases**:
- Company research
- Competitive intelligence
- Business partnership analysis
- Organizational structure mapping

#### Quick Search
**Endpoint**: `POST /research/quick-search`

Workflow sequence:
1. **Compliance** - Authorization validation
2. **Discovery** - Fast multi-source search

**Use Cases**:
- Fast information lookups
- Initial research scoping
- Quick fact verification

## API Usage

### Comprehensive Example: Professional Research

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
      "justification": "Pre-employment screening for VP Engineering role",
      "documented_lawful_basis": "Employment vetting policy - authorized by HR Department"
    }
  }'
```

### Response Structure

```json
{
  "workflow_id": "workflow_1702500000.0",
  "status": "COMPLETED",
  "timestamp": "2024-12-14T10:00:00Z",
  "phases": {
    "compliance": {
      "status": "APPROVED",
      "content": "✓ COMPLIANCE APPROVED - Request meets all requirements"
    },
    "discovery": {
      "status": "SUCCESS",
      "results_found": 25,
      "top_results": [...]
    },
    "identity_verification": {
      "status": "SUCCESS",
      "candidates_verified": 1,
      "confidence": 0.95
    },
    "professional_analysis": {
      "status": "SUCCESS",
      "profile": {
        "name": "Jane Smith",
        "current_title": "Senior Engineer",
        "current_company": "Tech Corp",
        "career_analysis": {
          "career_stage": "senior",
          "total_years_experience": 8.5,
          "promotion_pattern": "promoted_internally"
        },
        "expertise": {
          "primary_skills": ["Python", "System Design", "Leadership"],
          "publications_count": 3,
          "patents_count": 1
        }
      }
    },
    "timeline": {
      "status": "SUCCESS",
      "total_events": 12,
      "events": [...],
      "milestones": [...]
    },
    "correlation": {
      "status": "SUCCESS",
      "relationships_found": 8,
      "network_metrics": {
        "total_nodes": 15,
        "total_edges": 8,
        "density": 0.076
      }
    }
  },
  "summary": {
    "total_sources_discovered": 25,
    "entities_identified": 1,
    "relationships_found": 8,
    "timeline_events": 12
  }
}
```

## Workflow Orchestration

### LangGraph-Inspired Architecture

The `ResearchWorkflow` class orchestrates multi-agent execution with:
- **Sequential execution**: Agents run in optimal order
- **Context passing**: Previous results inform subsequent agents
- **State management**: Shared research context across all agents
- **Error handling**: Graceful degradation if individual agents fail
- **History tracking**: Complete audit trail of workflow execution

### Agent Communication

Agents communicate through:
- **AgentMessage**: Structured message format with metadata
- **ResearchContext**: Shared execution context
- **Message History**: Available to all downstream agents

## Configuration

### Environment Variables (Phase 2)

```env
# Existing
OPENAI_API_KEY=your_key
DATABASE_URL=postgresql+asyncpg://...

# Phase 2 additions (optional)
GOOGLE_SEARCH_API_KEY=optional_for_discovery
LINKEDIN_SESSION_ID=optional_for_identity
NEWS_API_KEY=optional_for_discovery
```

## Testing

```bash
# Run all Phase 2 tests
pytest backend/tests/ -v

# Test specific agent
pytest backend/tests/test_discovery_agent.py -v
```

## Performance Characteristics

| Workflow | Agents | Est. Time | Use Case |
|----------|--------|-----------|----------|
| Quick Search | 2 | <1s | Initial lookups |
| Business Intelligence | 3 | 2-3s | Company research |
| Professional Research | 6 | 5-8s | Comprehensive analysis |

## Next Steps (Phase 3)

- Dashboard UI (React, Next.js)
- Interactive knowledge graph visualization
- Research execution interface
- Real-time WebSocket updates
- Voice command interface

## Technical Notes

### Agent Extensibility

New agents can be added by:
1. Extending `BaseAgent` class
2. Implementing `async def process(context: ResearchContext)`
3. Registering with `coordinator.register_agent(agent)`
4. Adding to workflow sequence

### Data Storage

Ready for integration:
- PostgreSQL for research results
- Neo4j for relationship graphs
- Redis for task queuing
- All configured in docker-compose.yml

### Scalability

Current implementation:
- Single-process, sequential agents
- Ready for LangGraph state graph integration
- Can be scaled to distributed orchestration

## Security & Compliance

All workflows enforce:
- ✓ Mandatory compliance validation first
- ✓ Authorization context requirement
- ✓ Audit trail for all operations
- ✓ Forbidden activity detection
- ✓ Data retention limits
- ✓ Transparent audit access

---

**Phase 2 Status**: ✓ Complete - 6 core agents + 3 workflow types
