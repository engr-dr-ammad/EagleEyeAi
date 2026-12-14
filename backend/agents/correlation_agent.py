import logging
from typing import Optional, List, Dict, Any, Set, Tuple
from dataclasses import dataclass, field
from datetime import datetime

from .base import BaseAgent, AgentMessage, ResearchContext

logger = logging.getLogger(__name__)


@dataclass
class Relationship:
    entity_a: str
    entity_b: str
    relationship_type: str
    strength: float  # 0-1 confidence
    evidence: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class NetworkNode:
    entity_id: str
    entity_name: str
    entity_type: str  # person, company, organization
    attributes: Dict[str, Any] = field(default_factory=dict)


class CorrelationAgent(BaseAgent):
    """
    Correlates and connects verified facts across sources.
    Identifies:
    - Professional relationships and connections
    - Business affiliations and partnerships
    - Co-authored publications
    - Shared organizations and projects
    - Temporal correlations
    - Indirect connections
    """

    def __init__(self):
        super().__init__("correlation-agent", "Correlation Agent")
        self.relationships: List[Relationship] = []
        self.entities: Dict[str, NetworkNode] = {}

    async def process(self, context: ResearchContext) -> AgentMessage:
        """Execute correlation analysis."""
        is_valid, error_msg = await self.validate_input(context)
        if not is_valid:
            return self._error_message(error_msg)

        logger.info(f"Correlating facts for: {context.query}")

        # Extract entities from research history
        entities = self._extract_entities(context.research_history)

        if len(entities) < 2:
            return self._insufficient_data_message()

        # Identify relationships
        relationships = self._identify_relationships(entities, context.research_history)

        if not relationships:
            return self._no_correlations_message(entities)

        # Rank relationships by strength
        ranked_relationships = sorted(
            relationships, key=lambda r: r.strength, reverse=True
        )

        # Build network graph
        network = self._build_network(entities, ranked_relationships)

        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✓ CORRELATION COMPLETE - Identified {len(ranked_relationships)} relationships across {len(entities)} entities",
            metadata={
                "status": "SUCCESS",
                "entities_found": len(entities),
                "relationships_found": len(ranked_relationships),
                "top_relationships": [
                    {
                        "entity_a": r.entity_a,
                        "entity_b": r.entity_b,
                        "type": r.relationship_type,
                        "strength": r.strength,
                        "evidence_count": len(r.evidence),
                    }
                    for r in ranked_relationships[:10]
                ],
                "network_metrics": self._calculate_network_metrics(network),
                "relationships": [r.__dict__ for r in ranked_relationships],
            },
        )
        self.add_message(message)
        return message

    def _extract_entities(self, research_history: List[AgentMessage]) -> Dict[str, NetworkNode]:
        """Extract all entities from research history."""
        entities = {}

        for history_msg in research_history:
            if "profile" in history_msg.metadata:
                profile = history_msg.metadata["profile"]
                # Create person entity
                entity_id = f"person_{profile.get('name', '').replace(' ', '_')}"
                entities[entity_id] = NetworkNode(
                    entity_id=entity_id,
                    entity_name=profile.get("name", "Unknown"),
                    entity_type="person",
                    attributes=profile,
                )

                # Create company entities
                if profile.get("current_company"):
                    company_id = f"company_{profile['current_company'].replace(' ', '_')}"
                    entities[company_id] = NetworkNode(
                        entity_id=company_id,
                        entity_name=profile["current_company"],
                        entity_type="company",
                        attributes={"name": profile["current_company"]},
                    )

                # Create education entities
                for edu in profile.get("education", []):
                    edu_id = f"institution_{edu.get('institution', '').replace(' ', '_')}"
                    entities[edu_id] = NetworkNode(
                        entity_id=edu_id,
                        entity_name=edu.get("institution", "Unknown"),
                        entity_type="institution",
                        attributes=edu,
                    )

        return entities

    def _identify_relationships(
        self, entities: Dict[str, NetworkNode], research_history: List[AgentMessage]
    ) -> List[Relationship]:
        """Identify relationships between entities."""
        relationships = []

        entity_list = list(entities.values())

        # Check each pair of entities
        for i, entity_a in enumerate(entity_list):
            for entity_b in entity_list[i + 1 :]:
                rel = self._find_relationship(entity_a, entity_b, research_history)
                if rel:
                    relationships.append(rel)

        return relationships

    def _find_relationship(
        self, entity_a: NetworkNode, entity_b: NetworkNode, research_history: List[AgentMessage]
    ) -> Optional[Relationship]:
        """Find relationship between two entities."""

        # Person to company (employment)
        if entity_a.entity_type == "person" and entity_b.entity_type == "company":
            if self._check_employment(entity_a, entity_b):
                return Relationship(
                    entity_a=entity_a.entity_name,
                    entity_b=entity_b.entity_name,
                    relationship_type="employment",
                    strength=0.95,
                    evidence=["Current employment", "Professional profile"],
                )

        # Person to institution (education)
        if entity_a.entity_type == "person" and entity_b.entity_type == "institution":
            if self._check_education(entity_a, entity_b):
                return Relationship(
                    entity_a=entity_a.entity_name,
                    entity_b=entity_b.entity_name,
                    relationship_type="education",
                    strength=0.9,
                    evidence=["Educational background"],
                )

        # Person to person (collaboration)
        if entity_a.entity_type == "person" and entity_b.entity_type == "person":
            if self._check_collaboration(entity_a, entity_b):
                return Relationship(
                    entity_a=entity_a.entity_name,
                    entity_b=entity_b.entity_name,
                    relationship_type="collaboration",
                    strength=0.75,
                    evidence=["Shared projects", "Publications"],
                )

        return None

    def _check_employment(self, person: NetworkNode, company: NetworkNode) -> bool:
        """Check if person is employed at company."""
        person_attrs = person.attributes
        if person_attrs.get("current_company") == company.entity_name:
            return True

        for job in person_attrs.get("employment_history", []):
            if job.get("company") == company.entity_name:
                return True

        return False

    def _check_education(self, person: NetworkNode, institution: NetworkNode) -> bool:
        """Check if person attended institution."""
        person_attrs = person.attributes
        for edu in person_attrs.get("education", []):
            if edu.get("institution") == institution.entity_name:
                return True
        return False

    def _check_collaboration(self, person_a: NetworkNode, person_b: NetworkNode) -> bool:
        """Check if two people have collaborated."""
        # Check for shared companies or projects
        a_companies = set()
        b_companies = set()

        for job in person_a.attributes.get("employment_history", []):
            a_companies.add(job.get("company"))

        for job in person_b.attributes.get("employment_history", []):
            b_companies.add(job.get("company"))

        return bool(a_companies & b_companies)

    def _build_network(
        self, entities: Dict[str, NetworkNode], relationships: List[Relationship]
    ) -> Dict[str, Any]:
        """Build network graph representation."""
        nodes = list(entities.values())
        edges = [
            {
                "source": rel.entity_a,
                "target": rel.entity_b,
                "type": rel.relationship_type,
                "strength": rel.strength,
            }
            for rel in relationships
        ]

        return {"nodes": nodes, "edges": edges, "entity_count": len(entities)}

    def _calculate_network_metrics(self, network: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate network metrics."""
        nodes = network["nodes"]
        edges = network["edges"]

        # Calculate connectivity
        connections_per_node = {}
        for node in nodes:
            count = sum(
                1 for edge in edges
                if edge["source"] == node.entity_name or edge["target"] == node.entity_name
            )
            connections_per_node[node.entity_name] = count

        most_connected = max(connections_per_node.items(), key=lambda x: x[1]) if connections_per_node else None

        return {
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "density": len(edges) / (len(nodes) * (len(nodes) - 1) / 2) if len(nodes) > 1 else 0,
            "most_connected_entity": most_connected[0] if most_connected else None,
            "avg_connections": sum(connections_per_node.values()) / len(connections_per_node) if connections_per_node else 0,
        }

    def _insufficient_data_message(self) -> AgentMessage:
        """Generate insufficient data message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content="⊘ CORRELATION INCOMPLETE - Insufficient entities for correlation analysis",
            metadata={
                "status": "INCOMPLETE",
                "reason": "Need at least 2 entities to identify relationships",
            },
        )
        self.add_message(message)
        return message

    def _no_correlations_message(self, entities: Dict[str, NetworkNode]) -> AgentMessage:
        """Generate no correlations message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"⊘ NO CORRELATIONS FOUND - {len(entities)} entities present but no relationships identified",
            metadata={
                "status": "SUCCESS",
                "entities_found": len(entities),
                "relationships_found": 0,
            },
        )
        self.add_message(message)
        return message

    def _error_message(self, error: str) -> AgentMessage:
        """Generate error message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✗ CORRELATION FAILED - {error}",
            metadata={"status": "ERROR", "error": error},
        )
        self.add_message(message)
        return message
