import logging
from typing import Optional, List, Dict, Any
from datetime import datetime

from agents import (
    AgentCoordinator,
    ComplianceAgent,
    ResearchContext,
    AgentMessage,
)
from agents.discovery_agent import DiscoveryAgent
from agents.identity_agent import IdentityAgent
from agents.professional_agent import ProfessionalAgent
from agents.correlation_agent import CorrelationAgent
from agents.timeline_agent import TimelineAgent

logger = logging.getLogger(__name__)


class ResearchWorkflow:
    """
    LangGraph-inspired multi-agent research workflow orchestrator.
    Coordinates sequential and parallel agent execution with state management.
    """

    def __init__(self):
        self.coordinator = AgentCoordinator()
        self._initialize_agents()
        self.workflow_history: List[Dict[str, Any]] = []

    def _initialize_agents(self) -> None:
        """Initialize all research agents."""
        self.compliance_agent = ComplianceAgent()
        self.discovery_agent = DiscoveryAgent()
        self.identity_agent = IdentityAgent()
        self.professional_agent = ProfessionalAgent()
        self.correlation_agent = CorrelationAgent()
        self.timeline_agent = TimelineAgent()

        self.coordinator.register_agent(self.compliance_agent)
        self.coordinator.register_agent(self.discovery_agent)
        self.coordinator.register_agent(self.identity_agent)
        self.coordinator.register_agent(self.professional_agent)
        self.coordinator.register_agent(self.correlation_agent)
        self.coordinator.register_agent(self.timeline_agent)

        logger.info("All agents initialized and registered")

    async def execute_professional_research(
        self, context: ResearchContext
    ) -> Dict[str, Any]:
        """
        Execute complete professional background research workflow.
        Orchestrates agents in optimal sequence:
        1. Compliance validation (gatekeeper)
        2. Discovery (search and discovery)
        3. Identity verification (disambiguation)
        4. Professional analysis (profile building)
        5. Timeline construction (chronological events)
        6. Correlation (relationship mapping)
        """
        workflow_id = f"workflow_{datetime.utcnow().timestamp()}"
        logger.info(f"Starting professional research workflow: {workflow_id}")

        # Phase 1: Compliance check (mandatory gatekeeper)
        logger.info("Phase 1: Compliance validation")
        compliance_result = await self.coordinator.execute_agent(
            "compliance-agent", context
        )

        if compliance_result.metadata["status"] == "REJECTED":
            return self._workflow_rejected(workflow_id, compliance_result)

        # Phase 2: Discovery across public sources
        logger.info("Phase 2: Public source discovery")
        discovery_result = await self.coordinator.execute_agent(
            "discovery-agent", context
        )
        context.research_history.append(discovery_result)

        if discovery_result.metadata["status"] == "ERROR":
            return self._workflow_error(workflow_id, discovery_result)

        # Phase 3: Identity verification (if needed)
        logger.info("Phase 3: Identity verification")
        identity_result = await self.coordinator.execute_agent(
            "identity-agent", context
        )
        context.research_history.append(identity_result)

        # Phase 4: Professional intelligence analysis
        logger.info("Phase 4: Professional intelligence analysis")
        professional_result = await self.coordinator.execute_agent(
            "professional-agent", context
        )
        context.research_history.append(professional_result)

        # Phase 5: Timeline construction
        logger.info("Phase 5: Timeline construction")
        timeline_result = await self.coordinator.execute_agent(
            "timeline-agent", context
        )
        context.research_history.append(timeline_result)

        # Phase 6: Correlation and relationship mapping
        logger.info("Phase 6: Correlation analysis")
        correlation_result = await self.coordinator.execute_agent(
            "correlation-agent", context
        )
        context.research_history.append(correlation_result)

        # Compile results
        workflow_result = self._compile_results(
            workflow_id,
            compliance_result,
            discovery_result,
            identity_result,
            professional_result,
            timeline_result,
            correlation_result,
        )

        self.workflow_history.append(workflow_result)
        logger.info(f"Workflow completed: {workflow_id}")

        return workflow_result

    async def execute_business_intelligence(self, context: ResearchContext) -> Dict[str, Any]:
        """
        Execute business intelligence research workflow.
        Focuses on company and corporate information.
        """
        workflow_id = f"workflow_{datetime.utcnow().timestamp()}"
        logger.info(f"Starting business intelligence workflow: {workflow_id}")

        # Compliance check
        compliance_result = await self.coordinator.execute_agent(
            "compliance-agent", context
        )

        if compliance_result.metadata["status"] == "REJECTED":
            return self._workflow_rejected(workflow_id, compliance_result)

        # Discovery (business-focused)
        discovery_result = await self.coordinator.execute_agent(
            "discovery-agent", context
        )
        context.research_history.append(discovery_result)

        # Correlation (relationship mapping)
        correlation_result = await self.coordinator.execute_agent(
            "correlation-agent", context
        )
        context.research_history.append(correlation_result)

        return self._compile_results(
            workflow_id,
            compliance_result,
            discovery_result,
            None,
            None,
            None,
            correlation_result,
        )

    async def execute_lightweight_search(self, context: ResearchContext) -> Dict[str, Any]:
        """
        Execute lightweight search workflow.
        Just compliance + discovery, faster execution.
        """
        workflow_id = f"workflow_{datetime.utcnow().timestamp()}"
        logger.info(f"Starting lightweight search workflow: {workflow_id}")

        # Compliance
        compliance_result = await self.coordinator.execute_agent(
            "compliance-agent", context
        )

        if compliance_result.metadata["status"] == "REJECTED":
            return self._workflow_rejected(workflow_id, compliance_result)

        # Discovery
        discovery_result = await self.coordinator.execute_agent(
            "discovery-agent", context
        )
        context.research_history.append(discovery_result)

        return self._compile_results(workflow_id, compliance_result, discovery_result)

    def _workflow_rejected(
        self, workflow_id: str, compliance_result: AgentMessage
    ) -> Dict[str, Any]:
        """Handle compliance rejection."""
        return {
            "workflow_id": workflow_id,
            "status": "REJECTED",
            "timestamp": datetime.utcnow().isoformat(),
            "reason": compliance_result.content,
            "audit_trail": compliance_result.metadata.get("audit_trail", []),
        }

    def _workflow_error(
        self, workflow_id: str, failed_result: AgentMessage
    ) -> Dict[str, Any]:
        """Handle workflow error."""
        return {
            "workflow_id": workflow_id,
            "status": "ERROR",
            "timestamp": datetime.utcnow().isoformat(),
            "error": failed_result.content,
            "failed_agent": failed_result.agent_id,
        }

    def _compile_results(
        self,
        workflow_id: str,
        compliance: AgentMessage,
        discovery: Optional[AgentMessage] = None,
        identity: Optional[AgentMessage] = None,
        professional: Optional[AgentMessage] = None,
        timeline: Optional[AgentMessage] = None,
        correlation: Optional[AgentMessage] = None,
    ) -> Dict[str, Any]:
        """Compile all agent results into final report."""
        return {
            "workflow_id": workflow_id,
            "status": "COMPLETED",
            "timestamp": datetime.utcnow().isoformat(),
            "phases": {
                "compliance": compliance.__dict__ if compliance else None,
                "discovery": discovery.__dict__ if discovery else None,
                "identity_verification": identity.__dict__ if identity else None,
                "professional_analysis": professional.__dict__ if professional else None,
                "timeline": timeline.__dict__ if timeline else None,
                "correlation": correlation.__dict__ if correlation else None,
            },
            "summary": self._generate_summary(
                discovery, identity, professional, timeline, correlation
            ),
        }

    def _generate_summary(
        self,
        discovery: Optional[AgentMessage],
        identity: Optional[AgentMessage],
        professional: Optional[AgentMessage],
        timeline: Optional[AgentMessage],
        correlation: Optional[AgentMessage],
    ) -> Dict[str, Any]:
        """Generate workflow summary."""
        summary = {
            "total_sources_discovered": 0,
            "entities_identified": 0,
            "relationships_found": 0,
            "timeline_events": 0,
        }

        if discovery and "results_found" in discovery.metadata:
            summary["total_sources_discovered"] = discovery.metadata["results_found"]

        if identity and "candidates_verified" in identity.metadata:
            summary["entities_identified"] = identity.metadata["candidates_verified"]

        if correlation and "relationships_found" in correlation.metadata:
            summary["relationships_found"] = correlation.metadata["relationships_found"]

        if timeline and "total_events" in timeline.metadata:
            summary["timeline_events"] = timeline.metadata["total_events"]

        return summary

    def get_workflow_history(self) -> List[Dict[str, Any]]:
        """Retrieve workflow execution history."""
        return self.workflow_history

    def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all agents."""
        return {
            "agents": [
                {
                    "id": agent.agent_id,
                    "name": agent.name,
                    "message_count": len(agent.get_history()),
                }
                for agent in self.coordinator.agents.values()
            ],
            "total_workflows_executed": len(self.workflow_history),
        }


# Global workflow instance
research_workflow = ResearchWorkflow()
