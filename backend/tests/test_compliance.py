import pytest
from datetime import datetime, timedelta
from compliance import (
    ComplianceEngine,
    AuthorizationContext,
    ResearchPurpose,
    ForbiddenActivity,
)


@pytest.fixture
def compliance_engine():
    return ComplianceEngine()


@pytest.fixture
def valid_auth_context():
    return AuthorizationContext(
        purpose=ResearchPurpose.PROFESSIONAL_BACKGROUND,
        requestor_id="user_123",
        requestor_organization="Acme Corp",
        authorized_target="John Smith",
        justification="Pre-employment screening",
        documented_lawful_basis="Employment vetting policy",
        created_at=datetime.utcnow(),
        expires_at=datetime.utcnow() + timedelta(days=30),
    )


def test_valid_authorization(compliance_engine, valid_auth_context):
    """Test valid authorization passes."""
    valid, msg = compliance_engine.validate_authorization(valid_auth_context)
    assert valid is True
    assert msg is None


def test_expired_authorization(compliance_engine, valid_auth_context):
    """Test expired authorization is rejected."""
    valid_auth_context.expires_at = datetime.utcnow() - timedelta(days=1)
    valid, msg = compliance_engine.validate_authorization(valid_auth_context)
    assert valid is False
    assert "expired" in msg.lower()


def test_forbidden_activity_detection(compliance_engine):
    """Test detection of forbidden activities."""
    query = "hack into the company database"
    allowed, msg, activity = compliance_engine.scan_for_forbidden_activities(
        query, "research instructions"
    )
    assert allowed is False
    assert activity == ForbiddenActivity.DEVICE_HACKING


def test_facial_recognition_blocked(compliance_engine):
    """Test facial recognition is blocked."""
    query = "identify people using facial recognition"
    allowed, msg, activity = compliance_engine.scan_for_forbidden_activities(
        query, "research instructions"
    )
    assert allowed is False
    assert activity == ForbiddenActivity.FACIAL_RECOGNITION_ID


def test_legitimate_query_allowed(compliance_engine):
    """Test legitimate queries pass."""
    query = "Find professional background and LinkedIn profile"
    allowed, msg, activity = compliance_engine.scan_for_forbidden_activities(
        query, "public professional information"
    )
    assert allowed is True
    assert msg is None
    assert activity is None


def test_research_scope_validation(compliance_engine):
    """Test research scope validation."""
    purpose = ResearchPurpose.DIGITAL_FOOTPRINT_AUDIT
    query = "find leaked passwords"
    in_scope, msg = compliance_engine.validate_research_scope(purpose, query)
    assert in_scope is False


def test_audit_logging(compliance_engine):
    """Test audit trail generation."""
    query = "find public professional information"
    allowed, msg, activity = compliance_engine.scan_for_forbidden_activities(
        query, "research"
    )
    audit_trail = compliance_engine.get_audit_trail()
    assert len(audit_trail) > 0
    assert audit_trail[-1]["event"] == "COMPLIANCE_CHECK_PASSED"
