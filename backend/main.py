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
from reporting import report_generator
from workspaces import workspace_manager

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


# Phase 4: Report Generation
@app.post("/reports/generate")
async def generate_report(request: ResearchRequest, format: str = "json"):
    """Generate research report in specified format (json, csv, txt)."""
    try:
        # Validate research first
        validation_response = await validate_research(request)
        if validation_response["status"] == "rejected":
            raise HTTPException(status_code=403, detail="Research validation failed")

        # Execute research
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

        result = await research_workflow.execute_professional_research(research_context)
        report = report_generator.generate_report(result, format=format)
        return report

    except Exception as e:
        logger.error(f"Report generation failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Phase 4: Workspace Management
@app.post("/workspaces/create")
async def create_workspace(name: str, owner_id: str, description: str = ""):
    """Create new workspace."""
    workspace = workspace_manager.create_workspace(name, owner_id, description)
    return {
        "status": "created",
        "workspace_id": workspace.workspace_id,
        "name": workspace.name,
        "owner_id": workspace.owner_id,
        "created_at": workspace.created_at.isoformat(),
    }


@app.get("/workspaces/{workspace_id}/status")
async def get_workspace_status(workspace_id: str):
    """Get workspace status and statistics."""
    status = workspace_manager.get_workspace_status(workspace_id)
    return status


@app.get("/workspaces")
async def list_workspaces(owner_id: Optional[str] = None):
    """List all workspaces, optionally filtered by owner."""
    workspaces = workspace_manager.list_workspaces(owner_id)
    return {
        "count": len(workspaces),
        "workspaces": [
            {
                "workspace_id": ws.workspace_id,
                "name": ws.name,
                "owner_id": ws.owner_id,
                "created_at": ws.created_at.isoformat(),
            }
            for ws in workspaces
        ],
    }


@app.post("/workspaces/{workspace_id}/members")
async def add_workspace_member(workspace_id: str, member_id: str):
    """Add member to workspace."""
    success = workspace_manager.add_member(workspace_id, member_id)
    return {
        "status": "success" if success else "failed",
        "member_added": success,
        "workspace_id": workspace_id,
        "member_id": member_id,
    }


@app.delete("/workspaces/{workspace_id}/members/{member_id}")
async def remove_workspace_member(workspace_id: str, member_id: str):
    """Remove member from workspace."""
    success = workspace_manager.remove_member(workspace_id, member_id)
    return {
        "status": "success" if success else "failed",
        "member_removed": success,
        "workspace_id": workspace_id,
        "member_id": member_id,
    }


@app.post("/workspaces/{workspace_id}/research")
async def add_research_to_workspace(workspace_id: str, research_result: Dict[str, Any]):
    """Add research result to workspace history."""
    success = workspace_manager.add_research_to_workspace(workspace_id, research_result)
    return {
        "status": "success" if success else "failed",
        "added": success,
        "workspace_id": workspace_id,
    }


@app.get("/workspaces/{workspace_id}/research-history")
async def get_workspace_research_history(workspace_id: str):
    """Get research history for workspace."""
    history = workspace_manager.get_workspace_research_history(workspace_id)
    return {
        "workspace_id": workspace_id,
        "research_count": len(history),
        "history": history[-20:],  # Last 20 research items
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
