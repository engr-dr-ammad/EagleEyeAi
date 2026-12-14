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

logging.basicConfig(level=settings.log_level)
logger = logging.getLogger(__name__)

# Global instances
compliance_agent = ComplianceAgent()
coordinator = AgentCoordinator()
coordinator.register_agent(compliance_agent)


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
        compliance_result = await coordinator.execute_agent(
            "compliance-agent", research_context
        )

        if compliance_result.metadata["status"] == "REJECTED":
            return ResearchResponse(
                status="rejected",
                message=compliance_result.content,
                metadata=compliance_result.metadata,
                audit_trail=compliance_agent.get_audit_trail(),
            )

        return ResearchResponse(
            status="approved",
            message=compliance_result.content,
            metadata=compliance_result.metadata,
            audit_trail=compliance_agent.get_audit_trail(),
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Research validation error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/research/execute")
async def execute_research(request: ResearchRequest):
    """
    Execute full research workflow.
    Prerequisites: Request must pass compliance validation first.
    """
    # First, validate compliance
    validation_response = await validate_research(request)

    if validation_response["status"] == "rejected":
        raise HTTPException(
            status_code=403,
            detail={
                "message": validation_response["message"],
                "audit_trail": validation_response["audit_trail"],
            },
        )

    return {
        "status": "execution_initiated",
        "message": "Research request queued for multi-agent processing",
        "request_id": f"research_{datetime.utcnow().timestamp()}",
        "compliance": validation_response,
    }


@app.get("/agents/status")
async def get_agent_status():
    """Retrieve status of all registered agents."""
    return {
        "agents": [
            {
                "id": agent.agent_id,
                "name": agent.name,
                "message_count": len(agent.get_history()),
            }
            for agent in coordinator.agents.values()
        ],
        "execution_history_size": len(coordinator.get_execution_history()),
    }


@app.get("/")
async def root():
    """API root endpoint."""
    return {
        "name": "Eagle Eye AI",
        "version": "1.0.0",
        "mode": "Phase 1 - Backend Foundation",
        "endpoints": {
            "health": "/health",
            "research_validate": "/research/validate",
            "research_execute": "/research/execute",
            "agents_status": "/agents/status",
            "compliance_audit": "/compliance/audit-trail",
        },
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        log_level=settings.log_level.lower(),
    )
