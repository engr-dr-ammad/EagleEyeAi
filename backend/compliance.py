import logging
from datetime import datetime
from typing import Optional, Dict, Any, List
from enum import Enum
from dataclasses import dataclass
import json

logger = logging.getLogger(__name__)


class ResearchPurpose(str, Enum):
    PROFESSIONAL_BACKGROUND = "professional_background"
    BUSINESS_INTELLIGENCE = "business_intelligence"
    CORPORATE_DUE_DILIGENCE = "corporate_due_diligence"
    DIGITAL_FOOTPRINT_AUDIT = "digital_footprint_audit"
    ACADEMIC_INTELLIGENCE = "academic_intelligence"
    PUBLIC_NEWS_ANALYSIS = "public_news_analysis"
    CYBERSECURITY_THREAT_INTELLIGENCE = "cybersecurity_threat_intelligence"


class ForbiddenActivity(str, Enum):
    UNAUTHORIZED_CAMERA_ACCESS = "unauthorized_camera_access"
    PERSONAL_LOCATION_TRACKING = "personal_location_tracking"
    PRIVATE_COMMUNICATIONS_INTERCEPTION = "private_communications_interception"
    DEVICE_HACKING = "device_hacking"
    FACIAL_RECOGNITION_ID = "facial_recognition_identification"
    PRIVATE_ADDRESS_COLLECTION = "private_address_collection"
    DEANONYMIZATION = "deanonymization"
    COVERT_SURVEILLANCE = "covert_surveillance"
    STOLEN_DATA_ACCESS = "stolen_data_access"
    INVASIVE_RELATIONSHIP_PROFILING = "invasive_relationship_profiling"
    UNAUTHORIZED_MONITORING = "unauthorized_monitoring"


@dataclass
class AuthorizationContext:
    purpose: ResearchPurpose
    requestor_id: str
    requestor_organization: str
    authorized_target: str
    justification: str
    documented_lawful_basis: str
    created_at: datetime
    expires_at: Optional[datetime] = None

    def is_valid(self) -> bool:
        if self.expires_at and datetime.utcnow() > self.expires_at:
            return False
        return bool(
            self.purpose
            and self.requestor_id
            and self.documented_lawful_basis
            and self.justification
        )


class ComplianceEngine:
    """
    Mandatory compliance enforcement layer.
    All research actions must pass compliance validation before execution.
    """

    FORBIDDEN_KEYWORDS = {
        "hack": ForbiddenActivity.DEVICE_HACKING,
        "intercept": ForbiddenActivity.PRIVATE_COMMUNICATIONS_INTERCEPTION,
        "facial recognition": ForbiddenActivity.FACIAL_RECOGNITION_ID,
        "deanonymize": ForbiddenActivity.DEANONYMIZATION,
        "surveillance": ForbiddenActivity.COVERT_SURVEILLANCE,
        "tracking": ForbiddenActivity.PERSONAL_LOCATION_TRACKING,
        "leaked database": ForbiddenActivity.STOLEN_DATA_ACCESS,
        "dark web": ForbiddenActivity.STOLEN_DATA_ACCESS,
        "private address": ForbiddenActivity.PRIVATE_ADDRESS_COLLECTION,
        "phone number": ForbiddenActivity.PRIVATE_ADDRESS_COLLECTION,
        "social security": ForbiddenActivity.PRIVATE_ADDRESS_COLLECTION,
    }

    def __init__(self):
        self.audit_log: List[Dict[str, Any]] = []

    def validate_authorization(
        self, context: AuthorizationContext
    ) -> tuple[bool, Optional[str]]:
        """Validate authorization context is complete and legitimate."""
        if not context.is_valid():
            msg = "Authorization context is invalid or expired"
            self._audit_log(
                "AUTHORIZATION_FAILED",
                {"reason": msg, "context": context.__dict__},
            )
            return False, msg

        return True, None

    def scan_for_forbidden_activities(
        self, query: str, instructions: str
    ) -> tuple[bool, Optional[str], Optional[ForbiddenActivity]]:
        """Scan research request for forbidden activities."""
        combined_text = (query + " " + instructions).lower()

        for keyword, activity in self.FORBIDDEN_KEYWORDS.items():
            if keyword in combined_text:
                msg = (
                    f"Research request violates forbidden activity: {activity.value}"
                )
                self._audit_log(
                    "FORBIDDEN_ACTIVITY_DETECTED",
                    {
                        "activity": activity.value,
                        "keyword": keyword,
                        "query": query,
                    },
                )
                return False, msg, activity

        return True, None, None

    def validate_research_scope(
        self, purpose: ResearchPurpose, query: str
    ) -> tuple[bool, Optional[str]]:
        """Ensure research stays within authorized scope."""
        if purpose == ResearchPurpose.DIGITAL_FOOTPRINT_AUDIT:
            if any(
                term in query.lower()
                for term in ["private", "leaked", "breach", "stolen"]
            ):
                msg = "Query exceeds scope of digital footprint audit"
                self._audit_log(
                    "SCOPE_VIOLATION",
                    {"purpose": purpose.value, "query": query},
                )
                return False, msg

        return True, None

    def enforce_data_retention(
        self, max_retention_days: int
    ) -> Dict[str, Any]:
        """Return retention policy enforcement rules."""
        return {
            "max_retention_days": max_retention_days,
            "auto_delete_after_days": max_retention_days,
            "retain_aggregated_stats_only": True,
            "delete_pii_immediately": True,
        }

    def pre_execution_check(
        self,
        auth_context: AuthorizationContext,
        query: str,
        instructions: str,
    ) -> tuple[bool, Optional[str]]:
        """
        Mandatory pre-execution compliance check.
        All research must pass this before any action is taken.
        """
        # 1. Validate authorization
        valid, msg = self.validate_authorization(auth_context)
        if not valid:
            return False, msg

        # 2. Scan for forbidden activities
        allowed, msg, activity = self.scan_for_forbidden_activities(query, instructions)
        if not allowed:
            return False, msg

        # 3. Validate research scope
        in_scope, msg = self.validate_research_scope(auth_context.purpose, query)
        if not in_scope:
            return False, msg

        self._audit_log("COMPLIANCE_CHECK_PASSED", {"query": query})
        return True, None

    def _audit_log(self, event: str, details: Dict[str, Any]) -> None:
        """Log compliance events for transparency and accountability."""
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event": event,
            "details": details,
        }
        self.audit_log.append(entry)
        logger.info(f"COMPLIANCE: {event} - {json.dumps(details)}")

    def get_audit_trail(self) -> List[Dict[str, Any]]:
        """Return compliance audit trail for review."""
        return self.audit_log


compliance_engine = ComplianceEngine()
