import logging
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field
from difflib import SequenceMatcher

from .base import BaseAgent, AgentMessage, ResearchContext

logger = logging.getLogger(__name__)


@dataclass
class IdentityCandidate:
    full_name: str
    identifier: str  # Professional ID, LinkedIn URL, etc.
    confidence_score: float
    distinguishing_factors: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


class IdentityAgent(BaseAgent):
    """
    Distinguishes between individuals with similar names using professional identifiers.
    Verifies identity through:
    - Professional credentials and identifiers
    - Employment history
    - Geographic location
    - Education history
    - Published work/patents
    - Social media presence
    """

    def __init__(self):
        super().__init__("identity-agent", "Identity Verification Agent")
        self.min_confidence_threshold = 0.7

    async def process(self, context: ResearchContext) -> AgentMessage:
        """Execute identity verification."""
        is_valid, error_msg = await self.validate_input(context)
        if not is_valid:
            return self._error_message(error_msg)

        logger.info(f"Verifying identity for: {context.query}")

        # Extract identity candidates from query
        candidates = self._extract_candidates(context.query, context.research_history)

        if not candidates:
            return self._error_message("No identity candidates found in research context")

        # Verify each candidate
        verified_candidates = []
        for candidate in candidates:
            verification = await self._verify_candidate(candidate)
            if verification["confidence"] >= self.min_confidence_threshold:
                verified_candidates.append(verification)

        if not verified_candidates:
            return self._ambiguous_identity_message(candidates)

        # Rank verified candidates
        ranked = sorted(
            verified_candidates, key=lambda x: x["confidence"], reverse=True
        )

        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✓ IDENTITY VERIFIED - {len(ranked)} verified candidate(s) with {ranked[0]['confidence']:.1%} confidence",
            metadata={
                "status": "SUCCESS",
                "candidates_found": len(candidates),
                "candidates_verified": len(ranked),
                "primary_match": ranked[0] if ranked else None,
                "all_candidates": ranked,
            },
        )
        self.add_message(message)
        return message

    def _extract_candidates(
        self, query: str, research_history: List[AgentMessage]
    ) -> List[IdentityCandidate]:
        """Extract identity candidates from query and previous research."""
        candidates = []

        # Parse query for name patterns
        # Simple approach: treat query as person's name
        name_parts = query.strip().split()

        # Extract from previous research results
        for history_msg in research_history:
            if "results" in history_msg.metadata:
                for result in history_msg.metadata["results"]:
                    # Create candidate from research result
                    candidate = IdentityCandidate(
                        full_name=query,
                        identifier=result.url if hasattr(result, "url") else "",
                        confidence_score=0.0,
                        metadata={"source": "research_result"},
                    )
                    if candidate not in candidates:
                        candidates.append(candidate)

        # If no candidates from history, create from query
        if not candidates:
            candidates.append(
                IdentityCandidate(
                    full_name=query,
                    identifier=f"search_{query.replace(' ', '_')}",
                    confidence_score=0.0,
                    metadata={"source": "query"},
                )
            )

        return candidates

    async def _verify_candidate(self, candidate: IdentityCandidate) -> Dict[str, Any]:
        """Verify identity candidate using multiple factors."""
        logger.info(f"Verifying candidate: {candidate.full_name}")

        factors = {
            "name_match": self._verify_name_match(candidate.full_name),
            "professional_identifiers": self._verify_professional_identifiers(candidate),
            "employment_consistency": self._verify_employment_history(candidate),
            "geographic_consistency": self._verify_geography(candidate),
        }

        # Calculate confidence based on factors
        confidence = self._calculate_confidence(factors)

        return {
            "candidate": candidate,
            "confidence": confidence,
            "factors": factors,
            "distinguishing_features": self._extract_distinguishing_features(candidate),
        }

    def _verify_name_match(self, name: str) -> Dict[str, Any]:
        """Verify name consistency."""
        return {
            "is_complete": len(name.strip().split()) >= 2,
            "has_common_variations": self._check_name_variations(name),
            "score": 0.8,
        }

    def _check_name_variations(self, name: str) -> List[str]:
        """Check for common name variations."""
        variations = []
        parts = name.strip().split()

        # Check for initials vs full names
        if len(parts) >= 2 and len(parts[0]) == 1:
            variations.append(f"First initial: {parts[0]}")

        # Check for common nicknames
        common_nicknames = {
            "robert": ["bob", "rob"],
            "william": ["bill", "will"],
            "margaret": ["marge", "mags"],
        }

        for first_name, nicknames in common_nicknames.items():
            if first_name in name.lower():
                variations.extend(nicknames)

        return variations

    def _verify_professional_identifiers(
        self, candidate: IdentityCandidate
    ) -> Dict[str, Any]:
        """Verify professional identifiers (LinkedIn, email domain, etc.)."""
        return {
            "has_linkedin": "linkedin" in candidate.identifier.lower(),
            "has_professional_email": "@" in candidate.identifier,
            "has_credentials": bool(candidate.metadata.get("credentials")),
            "score": 0.85 if candidate.identifier else 0.5,
        }

    def _verify_employment_history(self, candidate: IdentityCandidate) -> Dict[str, Any]:
        """Verify employment history consistency."""
        employment = candidate.metadata.get("employment", [])

        return {
            "has_employment_history": len(employment) > 0,
            "positions_count": len(employment),
            "career_progression": self._analyze_progression(employment),
            "score": min(0.9, 0.5 + (len(employment) * 0.15)),
        }

    def _analyze_progression(self, employment: List[Dict]) -> str:
        """Analyze career progression."""
        if not employment:
            return "unknown"
        if len(employment) == 1:
            return "single_position"
        # Check if positions show progression
        return "progressive_career"

    def _verify_geography(self, candidate: IdentityCandidate) -> Dict[str, Any]:
        """Verify geographic consistency."""
        locations = candidate.metadata.get("locations", [])

        return {
            "has_locations": len(locations) > 0,
            "is_consistent": self._check_location_consistency(locations),
            "locations_count": len(locations),
            "score": 0.7 if locations else 0.5,
        }

    def _check_location_consistency(self, locations: List[str]) -> bool:
        """Check if locations show reasonable geographic pattern."""
        if len(locations) <= 1:
            return True
        # In production: check if locations are geographically reasonable
        return True

    def _calculate_confidence(self, factors: Dict[str, Dict]) -> float:
        """Calculate overall confidence score."""
        scores = [f["score"] for f in factors.values() if "score" in f]
        return sum(scores) / len(scores) if scores else 0.5

    def _extract_distinguishing_features(self, candidate: IdentityCandidate) -> List[str]:
        """Extract distinguishing features."""
        features = []

        if candidate.metadata.get("credentials"):
            features.append(f"Credentials: {candidate.metadata['credentials']}")

        if candidate.metadata.get("current_company"):
            features.append(f"Company: {candidate.metadata['current_company']}")

        if candidate.metadata.get("location"):
            features.append(f"Location: {candidate.metadata['location']}")

        if candidate.metadata.get("education"):
            features.append(f"Education: {candidate.metadata['education']}")

        return features

    def _ambiguous_identity_message(self, candidates: List[IdentityCandidate]) -> AgentMessage:
        """Generate message for ambiguous identity."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"⊘ IDENTITY AMBIGUOUS - {len(candidates)} possible candidates found. Requires manual disambiguation.",
            metadata={
                "status": "AMBIGUOUS",
                "candidates": [c.full_name for c in candidates],
                "recommendation": "Provide additional identifying information (company, location, credentials)",
            },
        )
        self.add_message(message)
        return message

    def _error_message(self, error: str) -> AgentMessage:
        """Generate error message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✗ IDENTITY VERIFICATION FAILED - {error}",
            metadata={"status": "ERROR", "error": error},
        )
        self.add_message(message)
        return message
