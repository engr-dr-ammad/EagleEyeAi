from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, List
from dataclasses import dataclass
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


@dataclass
class AgentMessage:
    agent_id: str
    content: str
    metadata: Dict[str, Any]
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()


@dataclass
class ResearchContext:
    query: str
    purpose: str
    requestor_id: str
    authorization_context: Dict[str, Any]
    research_history: List[AgentMessage] = None

    def __post_init__(self):
        if self.research_history is None:
            self.research_history = []


class BaseAgent(ABC):
    """Base class for all Eagle Eye agents."""

    def __init__(self, agent_id: str, name: str):
        self.agent_id = agent_id
        self.name = name
        self.message_history: List[AgentMessage] = []

    @abstractmethod
    async def process(self, context: ResearchContext) -> AgentMessage:
        """Process research request and return result."""
        pass

    def add_message(self, message: AgentMessage) -> None:
        """Record agent message in history."""
        self.message_history.append(message)
        logger.info(f"{self.name}: {message.content}")

    def get_history(self) -> List[AgentMessage]:
        """Retrieve agent message history."""
        return self.message_history

    async def validate_input(self, context: ResearchContext) -> tuple[bool, Optional[str]]:
        """Validate input before processing."""
        if not context.query or not context.query.strip():
            return False, "Query cannot be empty"
        if not context.authorization_context:
            return False, "Authorization context required"
        return True, None


class AgentCoordinator:
    """Coordinates multi-agent research execution."""

    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.execution_history: List[Dict[str, Any]] = []

    def register_agent(self, agent: BaseAgent) -> None:
        """Register agent for coordination."""
        self.agents[agent.agent_id] = agent
        logger.info(f"Agent registered: {agent.name}")

    async def execute_agent(
        self, agent_id: str, context: ResearchContext
    ) -> Optional[AgentMessage]:
        """Execute specific agent with research context."""
        if agent_id not in self.agents:
            logger.error(f"Agent not found: {agent_id}")
            return None

        agent = self.agents[agent_id]
        try:
            message = await agent.process(context)
            self.execution_history.append(
                {
                    "agent_id": agent_id,
                    "timestamp": datetime.utcnow().isoformat(),
                    "success": True,
                }
            )
            return message
        except Exception as e:
            logger.error(f"Agent execution failed: {agent_id} - {str(e)}")
            self.execution_history.append(
                {
                    "agent_id": agent_id,
                    "timestamp": datetime.utcnow().isoformat(),
                    "success": False,
                    "error": str(e),
                }
            )
            return None

    async def execute_sequential(
        self, agent_ids: List[str], context: ResearchContext
    ) -> List[AgentMessage]:
        """Execute agents sequentially."""
        results = []
        for agent_id in agent_ids:
            message = await self.execute_agent(agent_id, context)
            if message:
                results.append(message)
                context.research_history.append(message)
        return results

    def get_execution_history(self) -> List[Dict[str, Any]]:
        """Retrieve execution history."""
        return self.execution_history
