import logging
from typing import Optional
from datetime import datetime

from .base import BaseAgent, AgentMessage, ResearchContext
from compliance import compliance_engine, AuthorizationContext, ResearchPurpose

logger = logging.getLogger(__name__)


class ComplianceAgent(BaseAgent):
    """
    Critical first-line enforcement agent.
    All research must pass compliance validation before proceeding.
    Operates at application and tool-access levels.
    """

    def __init__(self):
        super().__init__("compliance-agent", "Compliance Enforcement Agent")
        self.rejections = []

    async def process(self, context: ResearchContext) -> AgentMessage:
        """Execute compliance checks on research request."""

        # Validate input
        is_valid, error_msg = await self.validate_input(context)
        if not is_valid:
            return self._rejection_message(error_msg)

        # Reconstruct authorization context
        auth_data = context.authorization_context
        auth_context = AuthorizationContext(
            purpose=ResearchPurpose(auth_data.get("purpose")),
            requestor_id=auth_data.get("requestor_id"),
            requestor_organization=auth_data.get("requestor_organization"),
            authorized_target=auth_data.get("authorized_target"),
            justification=auth_data.get("justification"),
            documented_lawful_basis=auth_data.get("documented_lawful_basis"),
            created_at=datetime.fromisoformat(auth_data.get("created_at")),
            expires_at=(
                datetime.fromisoformat(auth_data.get("expires_at"))
                if auth_data.get("expires_at")
                else None
            ),
        )

        # Phase 1: Authorization validation
        allowed, msg = compliance_engine.validate_authorization(auth_context)
        if not allowed:
            return self._rejection_message(msg)

        # Phase 2: Forbidden activity detection
        allowed, msg, activity = compliance_engine.scan_for_forbidden_activities(
            context.query, context.purpose
        )
        if not allowed:
            self.rejections.append(
                {"activity": activity.value if activity else None, "query": context.query}
            )
            return self._rejection_message(msg)

        # Phase 3: Research scope validation
        allowed, msg = compliance_engine.validate_research_scope(
            auth_context.purpose, context.query
        )
        if not allowed:
            return self._rejection_message(msg)

        # All checks passed
        message = AgentMessage(
            agent_id=self.agent_id,
            content="✓ COMPLIANCE APPROVED - Request meets all authorization, scope and legality requirements.",
            metadata={
                "status": "APPROVED",
                "purpose": auth_context.purpose.value,
                "requestor": auth_context.requestor_id,
                "organization": auth_context.requestor_organization,
                "retention_policy": compliance_engine.enforce_data_retention(90),
                "audit_trail": compliance_engine.get_audit_trail(),
            },
        )
        self.add_message(message)
        return message

    def _rejection_message(self, reason: str) -> AgentMessage:
        """Generate compliance rejection message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✗ COMPLIANCE REJECTED - {reason}",
            metadata={
                "status": "REJECTED",
                "reason": reason,
                "audit_trail": compliance_engine.get_audit_trail(),
            },
        )
        self.add_message(message)
        return message

    def get_rejections(self):
        """Retrieve all compliance rejections."""
        return self.rejections

    def get_audit_trail(self):
        """Retrieve full compliance audit trail."""
        return compliance_engine.get_audit_trail()
