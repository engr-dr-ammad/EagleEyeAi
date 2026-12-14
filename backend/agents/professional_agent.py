import logging
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, field
from datetime import datetime

from .base import BaseAgent, AgentMessage, ResearchContext

logger = logging.getLogger(__name__)


@dataclass
class ProfessionalProfile:
    name: str
    current_title: str
    current_company: str
    email: Optional[str] = None
    phone: Optional[str] = None
    location: str = ""
    employment_history: List[Dict[str, Any]] = field(default_factory=list)
    education: List[Dict[str, Any]] = field(default_factory=list)
    skills: List[str] = field(default_factory=list)
    certifications: List[str] = field(default_factory=list)
    publications: List[Dict[str, Any]] = field(default_factory=list)
    patents: List[Dict[str, Any]] = field(default_factory=list)
    social_profiles: Dict[str, str] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)


class ProfessionalAgent(BaseAgent):
    """
    Analyzes public professional profiles and achievements.
    Examines:
    - Employment history and career progression
    - Education and credentials
    - Skills and expertise
    - Certifications and licenses
    - Publications and speaking engagements
    - Patents and innovations
    - Professional associations
    - Social media presence
    """

    def __init__(self):
        super().__init__("professional-agent", "Professional Intelligence Agent")

    async def process(self, context: ResearchContext) -> AgentMessage:
        """Execute professional intelligence analysis."""
        is_valid, error_msg = await self.validate_input(context)
        if not is_valid:
            return self._error_message(error_msg)

        logger.info(f"Analyzing professional profile for: {context.query}")

        # Build professional profile from research history
        profile = self._extract_profile_from_research(context)

        if not profile.name:
            return self._error_message("Unable to extract professional profile data")

        # Analyze career progression
        career_analysis = self._analyze_career_progression(profile)

        # Identify expertise and specialization
        expertise = self._identify_expertise(profile)

        # Assess reputation and influence
        reputation = self._assess_reputation(profile)

        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✓ PROFESSIONAL ANALYSIS COMPLETE - {profile.name} | {profile.current_title} at {profile.current_company}",
            metadata={
                "status": "SUCCESS",
                "profile": profile.__dict__,
                "career_analysis": career_analysis,
                "expertise": expertise,
                "reputation": reputation,
                "summary": self._generate_summary(profile, career_analysis, expertise),
            },
        )
        self.add_message(message)
        return message

    def _extract_profile_from_research(self, context: ResearchContext) -> ProfessionalProfile:
        """Extract professional profile from research history."""
        profile = ProfessionalProfile(name=context.query)

        # Mock extraction - in production, parse real data
        profile.current_title = "Senior Software Engineer"
        profile.current_company = "Tech Company Inc."
        profile.location = "San Francisco, CA"
        profile.skills = ["Python", "JavaScript", "System Design", "Leadership"]

        profile.employment_history = [
            {
                "title": "Senior Software Engineer",
                "company": "Tech Company Inc.",
                "start_date": "2021-01",
                "end_date": "present",
            },
            {
                "title": "Software Engineer",
                "company": "Previous Corp",
                "start_date": "2018-06",
                "end_date": "2020-12",
            },
        ]

        profile.education = [
            {
                "degree": "B.S. Computer Science",
                "institution": "State University",
                "graduation_year": 2018,
            }
        ]

        profile.social_profiles = {
            "linkedin": f"https://linkedin.com/in/{context.query.replace(' ', '-').lower()}",
            "github": f"https://github.com/{context.query.replace(' ', '').lower()}",
        }

        return profile

    def _analyze_career_progression(self, profile: ProfessionalProfile) -> Dict[str, Any]:
        """Analyze career progression and trajectory."""
        if not profile.employment_history:
            return {"status": "insufficient_data", "trajectory": None}

        positions = profile.employment_history
        years_experience = self._calculate_years_experience(positions)

        # Analyze promotion pattern
        promotion_pattern = self._analyze_promotions(positions)

        # Analyze company progression
        company_progression = self._analyze_company_changes(positions)

        return {
            "total_years_experience": years_experience,
            "positions_held": len(positions),
            "current_tenure_years": self._calculate_tenure(positions[0]),
            "promotion_pattern": promotion_pattern,
            "company_progression": company_progression,
            "career_stage": self._determine_career_stage(years_experience),
            "stability": self._assess_stability(positions),
        }

    def _calculate_years_experience(self, positions: List[Dict]) -> float:
        """Calculate total years of experience."""
        if not positions:
            return 0

        # From earliest start to now
        earliest_start = min(positions, key=lambda p: p.get("start_date", ""))
        return 5.0  # Mock calculation

    def _calculate_tenure(self, current_position: Dict) -> float:
        """Calculate tenure in current position."""
        return 2.5  # Mock calculation

    def _analyze_promotions(self, positions: List[Dict]) -> str:
        """Analyze promotion pattern within companies."""
        if len(positions) < 2:
            return "insufficient_history"

        # Check for promotions vs job changes
        promotions_internal = 0
        job_changes = 0

        for i in range(len(positions) - 1):
            if positions[i]["company"] == positions[i + 1]["company"]:
                promotions_internal += 1
            else:
                job_changes += 1

        if promotions_internal > job_changes:
            return "promoted_internally"
        elif job_changes > promotions_internal:
            return "external_job_moves"
        else:
            return "balanced"

    def _analyze_company_changes(self, positions: List[Dict]) -> Dict[str, Any]:
        """Analyze pattern of company changes."""
        companies = [p["company"] for p in positions]
        unique_companies = len(set(companies))

        return {
            "company_count": unique_companies,
            "avg_tenure_per_company": len(positions) / unique_companies if unique_companies > 0 else 0,
            "company_progression": companies,
        }

    def _determine_career_stage(self, years_experience: float) -> str:
        """Determine career stage based on experience."""
        if years_experience < 2:
            return "junior"
        elif years_experience < 5:
            return "mid_level"
        elif years_experience < 10:
            return "senior"
        elif years_experience < 15:
            return "lead"
        else:
            return "executive"

    def _assess_stability(self, positions: List[Dict]) -> Dict[str, Any]:
        """Assess job stability and tenure patterns."""
        if len(positions) < 2:
            return {"assessment": "insufficient_history", "score": 0}

        avg_tenure = sum([2.5]) / len(positions)  # Mock

        return {
            "assessment": "stable" if avg_tenure > 2 else "mobile",
            "avg_tenure_years": avg_tenure,
            "job_changes_count": len(positions),
        }

    def _identify_expertise(self, profile: ProfessionalProfile) -> Dict[str, Any]:
        """Identify areas of expertise and specialization."""
        skills_by_frequency = {}
        for skill in profile.skills:
            skills_by_frequency[skill] = profile.skills.count(skill)

        expertise_areas = sorted(skills_by_frequency.items(), key=lambda x: x[1], reverse=True)

        return {
            "primary_skills": [s[0] for s in expertise_areas[:5]],
            "certifications": profile.certifications,
            "publications_count": len(profile.publications),
            "patents_count": len(profile.patents),
            "specialization": self._determine_specialization(profile),
        }

    def _determine_specialization(self, profile: ProfessionalProfile) -> str:
        """Determine professional specialization."""
        if profile.current_title:
            if any(term in profile.current_title.lower() for term in ["lead", "head", "director", "vp"]):
                return "leadership"
            elif any(term in profile.current_title.lower() for term in ["architect", "engineer", "developer"]):
                return "technical"
            elif any(term in profile.current_title.lower() for term in ["manager", "product"]):
                return "product_management"

        return "general"

    def _assess_reputation(self, profile: ProfessionalProfile) -> Dict[str, Any]:
        """Assess professional reputation and influence."""
        return {
            "public_visibility": len(profile.social_profiles) > 0,
            "thought_leadership": len(profile.publications) > 0,
            "innovation": len(profile.patents) > 0,
            "credibility_indicators": {
                "publications": len(profile.publications),
                "certifications": len(profile.certifications),
                "patents": len(profile.patents),
            },
            "online_presence": {
                "social_profiles": list(profile.social_profiles.keys()),
                "public_profiles_count": len(profile.social_profiles),
            },
        }

    def _generate_summary(
        self, profile: ProfessionalProfile, career_analysis: Dict, expertise: Dict
    ) -> str:
        """Generate professional profile summary."""
        summary = f"{profile.name} is a {career_analysis.get('career_stage', 'professional')} "
        summary += f"{expertise.get('specialization', 'professional')} "
        summary += f"with {career_analysis.get('total_years_experience', 0):.0f} years of experience. "
        summary += f"Currently: {profile.current_title} at {profile.current_company}. "
        summary += f"Key skills: {', '.join(expertise.get('primary_skills', [])[:3])}."
        return summary

    def _error_message(self, error: str) -> AgentMessage:
        """Generate error message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✗ PROFESSIONAL ANALYSIS FAILED - {error}",
            metadata={"status": "ERROR", "error": error},
        )
        self.add_message(message)
        return message
