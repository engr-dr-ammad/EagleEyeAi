import logging
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

from .base import BaseAgent, AgentMessage, ResearchContext

logger = logging.getLogger(__name__)


class EventType(str, Enum):
    EMPLOYMENT = "employment"
    EDUCATION = "education"
    PUBLICATION = "publication"
    PATENT = "patent"
    AWARD = "award"
    NEWS = "news"
    CERTIFICATION = "certification"
    PROJECT = "project"


@dataclass
class TimelineEvent:
    date: str
    event_type: EventType
    title: str
    description: str
    organization: Optional[str] = None
    source: str = "research"
    confidence: float = 0.8
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __lt__(self, other):
        """Compare events by date."""
        try:
            self_date = datetime.fromisoformat(self.date.replace('Z', '+00:00'))
            other_date = datetime.fromisoformat(other.date.replace('Z', '+00:00'))
            return self_date < other_date
        except:
            return self.date < other.date


class TimelineAgent(BaseAgent):
    """
    Builds chronological records of public professional events.
    Creates timeline of:
    - Employment positions and transitions
    - Education milestones
    - Published work
    - Patents and innovations
    - Awards and recognitions
    - Public appearances and news
    - Certifications and credentials
    - Project involvement
    """

    def __init__(self):
        super().__init__("timeline-agent", "Timeline Agent")
        self.events: List[TimelineEvent] = []

    async def process(self, context: ResearchContext) -> AgentMessage:
        """Execute timeline analysis."""
        is_valid, error_msg = await self.validate_input(context)
        if not is_valid:
            return self._error_message(error_msg)

        logger.info(f"Building timeline for: {context.query}")

        # Extract events from research history
        events = self._extract_events_from_research(context.research_history)

        if not events:
            return self._no_events_message(context.query)

        # Sort chronologically
        sorted_events = sorted(events)

        # Analyze timeline patterns
        timeline_analysis = self._analyze_timeline(sorted_events)

        # Identify key milestones
        milestones = self._identify_milestones(sorted_events)

        # Detect timeline gaps or inconsistencies
        gaps = self._detect_gaps(sorted_events)

        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✓ TIMELINE CONSTRUCTED - {len(sorted_events)} events spanning {timeline_analysis['timespan_years']:.1f} years",
            metadata={
                "status": "SUCCESS",
                "total_events": len(sorted_events),
                "events": [e.__dict__ for e in sorted_events],
                "timeline_analysis": timeline_analysis,
                "milestones": [m.__dict__ for m in milestones],
                "gaps": gaps,
                "event_distribution": self._analyze_event_distribution(sorted_events),
            },
        )
        self.add_message(message)
        return message

    def _extract_events_from_research(self, research_history: List[AgentMessage]) -> List[TimelineEvent]:
        """Extract timeline events from research history."""
        events = []

        for history_msg in research_history:
            if "profile" in history_msg.metadata:
                profile = history_msg.metadata["profile"]

                # Extract employment events
                for job in profile.get("employment_history", []):
                    events.append(
                        TimelineEvent(
                            date=job.get("start_date", ""),
                            event_type=EventType.EMPLOYMENT,
                            title=f"Started position: {job.get('title')}",
                            description=f"Position as {job.get('title')} at {job.get('company')}",
                            organization=job.get("company"),
                            confidence=0.95,
                        )
                    )

                    if job.get("end_date"):
                        events.append(
                            TimelineEvent(
                                date=job.get("end_date"),
                                event_type=EventType.EMPLOYMENT,
                                title=f"Left position: {job.get('title')}",
                                description=f"Ended role as {job.get('title')} at {job.get('company')}",
                                organization=job.get("company"),
                                confidence=0.95,
                            )
                        )

                # Extract education events
                for edu in profile.get("education", []):
                    events.append(
                        TimelineEvent(
                            date=f"{edu.get('graduation_year', '')}-06-01",
                            event_type=EventType.EDUCATION,
                            title=f"Graduated: {edu.get('degree')}",
                            description=f"{edu.get('degree')} from {edu.get('institution')}",
                            organization=edu.get("institution"),
                            confidence=0.9,
                        )
                    )

                # Extract publications
                for pub in profile.get("publications", []):
                    events.append(
                        TimelineEvent(
                            date=pub.get("date", ""),
                            event_type=EventType.PUBLICATION,
                            title=pub.get("title", "Publication"),
                            description=pub.get("description", ""),
                            confidence=0.85,
                        )
                    )

                # Extract patents
                for patent in profile.get("patents", []):
                    events.append(
                        TimelineEvent(
                            date=patent.get("date", ""),
                            event_type=EventType.PATENT,
                            title=patent.get("title", "Patent"),
                            description=patent.get("description", ""),
                            confidence=0.85,
                        )
                    )

                # Extract certifications
                for cert in profile.get("certifications", []):
                    events.append(
                        TimelineEvent(
                            date=cert.get("date", "") if isinstance(cert, dict) else "",
                            event_type=EventType.CERTIFICATION,
                            title=f"Certification: {cert if isinstance(cert, str) else cert.get('title')}",
                            description="Professional certification obtained",
                            confidence=0.8,
                        )
                    )

        return [e for e in events if e.date]

    def _analyze_timeline(self, events: List[TimelineEvent]) -> Dict[str, Any]:
        """Analyze timeline characteristics."""
        if not events:
            return {"timespan_years": 0, "event_density": 0}

        try:
            first_date = datetime.fromisoformat(events[0].date.replace('Z', '+00:00'))
            last_date = datetime.fromisoformat(events[-1].date.replace('Z', '+00:00'))
            timespan = (last_date - first_date).days / 365.25
        except:
            timespan = 0

        # Event distribution by type
        event_counts = {}
        for event in events:
            event_counts[event.event_type.value] = event_counts.get(event.event_type.value, 0) + 1

        # Calculate event density (events per year)
        event_density = len(events) / timespan if timespan > 0 else 0

        return {
            "timespan_years": timespan,
            "event_density": event_density,
            "first_event_date": events[0].date,
            "last_event_date": events[-1].date,
            "event_counts_by_type": event_counts,
        }

    def _identify_milestones(self, events: List[TimelineEvent]) -> List[TimelineEvent]:
        """Identify key milestones in timeline."""
        milestones = []

        # First recorded activity
        if events:
            milestones.append(events[0])

        # Career transitions (employment changes)
        for i in range(len(events) - 1):
            if (
                events[i].event_type == EventType.EMPLOYMENT
                and events[i + 1].event_type == EventType.EMPLOYMENT
                and events[i].organization != events[i + 1].organization
            ):
                milestones.append(events[i + 1])

        # Significant achievements (patents, publications)
        for event in events:
            if event.event_type in [EventType.PATENT, EventType.AWARD]:
                milestones.append(event)

        # Last recorded activity
        if events and events[-1] not in milestones:
            milestones.append(events[-1])

        # Remove duplicates while preserving order
        seen = set()
        unique_milestones = []
        for milestone in milestones:
            key = (milestone.date, milestone.title)
            if key not in seen:
                seen.add(key)
                unique_milestones.append(milestone)

        return unique_milestones

    def _detect_gaps(self, events: List[TimelineEvent]) -> List[Dict[str, Any]]:
        """Detect gaps in timeline that might indicate missing data."""
        gaps = []

        if len(events) < 2:
            return gaps

        for i in range(len(events) - 1):
            try:
                current_date = datetime.fromisoformat(events[i].date.replace('Z', '+00:00'))
                next_date = datetime.fromisoformat(events[i + 1].date.replace('Z', '+00:00'))

                gap_days = (next_date - current_date).days

                # Flag gaps larger than 2 years
                if gap_days > 730:
                    gaps.append(
                        {
                            "start_date": events[i].date,
                            "end_date": events[i + 1].date,
                            "gap_days": gap_days,
                            "gap_years": gap_days / 365.25,
                            "severity": "major" if gap_days > 1825 else "moderate",
                        }
                    )
            except:
                continue

        return gaps

    def _analyze_event_distribution(self, events: List[TimelineEvent]) -> Dict[str, Any]:
        """Analyze distribution of events across categories."""
        distribution = {}

        for event in events:
            event_type = event.event_type.value
            distribution[event_type] = distribution.get(event_type, 0) + 1

        return distribution

    def _no_events_message(self, query: str) -> AgentMessage:
        """Generate no events message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"⊘ TIMELINE INCOMPLETE - No dated events found for {query}",
            metadata={
                "status": "INCOMPLETE",
                "reason": "Insufficient temporal data",
            },
        )
        self.add_message(message)
        return message

    def _error_message(self, error: str) -> AgentMessage:
        """Generate error message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✗ TIMELINE FAILED - {error}",
            metadata={"status": "ERROR", "error": error},
        )
        self.add_message(message)
        return message
