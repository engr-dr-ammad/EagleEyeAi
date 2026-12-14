import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

from config import settings
from agents import ComplianceAgent, AgentCoordinator, ResearchContext
from compliance import ResearchPurpose
from workflows import research_workflow

logging.basicConfig(level=settings.log_level)
logger = logging.getLogger(__name__)


class AuthorizationInput(BaseModel):
    purpose: str
    requestor_id: str
    requestor_organization: str
    authorized_target: str
    justification: str
    documented_lawful_basis: str
    expires_at: Optional[str] = None


class ResearchRequest(BaseModel):
    query: str
    authorization: AuthorizationInput


class ResearchResponse(BaseModel):
    status: str
    message: str
    metadata: Dict[str, Any]
    audit_trail: list


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Eagle Eye AI - Backend initialization complete")
    yield
    logger.info("Eagle Eye AI - Backend shutdown")


app = FastAPI(
    title="Eagle Eye AI - Intelligence Platform",
    version="1.0.0",
    description="Autonomous multi-agent intelligence research system",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.environment == "development" else ["https://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """System health check."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "environment": settings.environment,
    }


@app.get("/compliance/audit-trail")
async def get_compliance_audit():
    """Retrieve compliance audit trail for transparency."""
    return {
        "audit_trail": compliance_agent.get_audit_trail(),
        "rejections": compliance_agent.get_rejections(),
    }


@app.post("/research/validate", response_model=ResearchResponse)
async def validate_research(request: ResearchRequest):
    """
    Validate research request against compliance requirements.
    This is the first gate - all requests must pass compliance validation.
    """
    try:
        auth_context = {
            "purpose": request.authorization.purpose,
            "requestor_id": request.authorization.requestor_id,
            "requestor_organization": request.authorization.requestor_organization,
            "authorized_target": request.authorization.authorized_target,
            "justification": request.authorization.justification,
            "documented_lawful_basis": request.authorization.documented_lawful_basis,
            "created_at": datetime.utcnow().isoformat(),
            "expires_at": request.authorization.expires_at,
        }

        research_context = ResearchContext(
            query=request.query,
            purpose=request.authorization.purpose,
            requestor_id=request.authorization.requestor_id,
            authorization_context=auth_context,
        )

        # Execute compliance check
        compliance_result = await research_workflow.coordinator.execute_agent(
            "compliance-agent", research_context
        )

        if compliance_result.metadata["status"] == "REJECTED":
            return ResearchResponse(
                status="rejected",
                message=compliance_result.content,
                metadata=compliance_result.metadata,
                audit_trail=research_workflow.compliance_agent.get_audit_trail(),
            )

        return ResearchResponse(
            status="approved",
            message=compliance_result.content,
            metadata=compliance_result.metadata,
            audit_trail=research_workflow.compliance_agent.get_audit_trail(),
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Research validation error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/research/professional")
async def execute_professional_research(request: ResearchRequest):
    """
    Execute comprehensive professional background research.
    Workflow: Compliance → Discovery → Identity → Professional → Timeline → Correlation
    """
    try:
        auth_context = {
            "purpose": request.authorization.purpose,
            "requestor_id": request.authorization.requestor_id,
            "requestor_organization": request.authorization.requestor_organization,
            "authorized_target": request.authorization.authorized_target,
            "justification": request.authorization.justification,
            "documented_lawful_basis": request.authorization.documented_lawful_basis,
            "created_at": datetime.utcnow().isoformat(),
            "expires_at": request.authorization.expires_at,
        }

        research_context = ResearchContext(
            query=request.query,
            purpose=request.authorization.purpose,
            requestor_id=request.authorization.requestor_id,
            authorization_context=auth_context,
        )

        # Execute professional research workflow
        result = await research_workflow.execute_professional_research(research_context)
        return result

    except Exception as e:
        logger.error(f"Professional research error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/research/business-intelligence")
async def execute_business_intelligence(request: ResearchRequest):
    """
    Execute business intelligence research workflow.
    Focuses on company and corporate information.
    """
    try:
        auth_context = {
            "purpose": request.authorization.purpose,
            "requestor_id": request.authorization.requestor_id,
            "requestor_organization": request.authorization.requestor_organization,
            "authorized_target": request.authorization.authorized_target,
            "justification": request.authorization.justification,
            "documented_lawful_basis": request.authorization.documented_lawful_basis,
            "created_at": datetime.utcnow().isoformat(),
            "expires_at": request.authorization.expires_at,
        }

        research_context = ResearchContext(
            query=request.query,
            purpose=request.authorization.purpose,
            requestor_id=request.authorization.requestor_id,
            authorization_context=auth_context,
        )

        result = await research_workflow.execute_business_intelligence(research_context)
        return result

    except Exception as e:
        logger.error(f"Business intelligence error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/research/quick-search")
async def execute_quick_search(request: ResearchRequest):
    """
    Execute lightweight search workflow (compliance + discovery only).
    Fastest execution for basic searches.
    """
    try:
        auth_context = {
            "purpose": request.authorization.purpose,
            "requestor_id": request.authorization.requestor_id,
            "requestor_organization": request.authorization.requestor_organization,
            "authorized_target": request.authorization.authorized_target,
            "justification": request.authorization.justification,
            "documented_lawful_basis": request.authorization.documented_lawful_basis,
            "created_at": datetime.utcnow().isoformat(),
            "expires_at": request.authorization.expires_at,
        }

        research_context = ResearchContext(
            query=request.query,
            purpose=request.authorization.purpose,
            requestor_id=request.authorization.requestor_id,
            authorization_context=auth_context,
        )

        result = await research_workflow.execute_lightweight_search(research_context)
        return result

    except Exception as e:
        logger.error(f"Quick search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/agents/status")
async def get_agent_status():
    """Retrieve status of all registered agents."""
    return research_workflow.get_agent_status()


@app.get("/workflows/history")
async def get_workflow_history():
    """Retrieve workflow execution history."""
    return {
        "total_workflows": len(research_workflow.get_workflow_history()),
        "workflows": research_workflow.get_workflow_history()[-20:],
    }


@app.get("/workflows/status")
async def get_workflow_status():
    """Retrieve current workflow status."""
    return {
        "workflow_types": [
            "professional_research",
            "business_intelligence",
            "quick_search",
        ],
        "agent_summary": research_workflow.get_agent_status(),
    }


@app.get("/")
async def root():
    """API root endpoint."""
    return {
        "name": "Eagle Eye AI",
        "version": "2.0.0",
        "mode": "Phase 2 - Core Agents & Workflows",
        "endpoints": {
            "health": "/health",
            "compliance_audit": "/compliance/audit-trail",
            "research": {
                "validate": "/research/validate",
                "professional": "/research/professional",
                "business_intelligence": "/research/business-intelligence",
                "quick_search": "/research/quick-search",
            },
            "agents": {
                "status": "/agents/status",
            },
            "workflows": {
                "status": "/workflows/status",
                "history": "/workflows/history",
            },
        },
        "agents": [
            "ComplianceAgent",
            "DiscoveryAgent",
            "IdentityAgent",
            "ProfessionalAgent",
            "CorrelationAgent",
            "TimelineAgent",
        ],
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        log_level=settings.log_level.lower(),
    )
