import json
import logging
from typing import Dict, Any, Optional
from datetime import datetime
from dataclasses import asdict
from io import BytesIO

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generate intelligence reports in multiple formats."""

    def __init__(self):
        self.report_format = "json"

    def generate_json_report(self, workflow_result: Dict[str, Any]) -> str:
        """Generate JSON report."""
        report = {
            "metadata": {
                "generated_at": datetime.utcnow().isoformat(),
                "version": "1.0",
                "format": "json",
            },
            "workflow": workflow_result,
        }
        return json.dumps(report, indent=2, default=str)

    def generate_csv_report(self, workflow_result: Dict[str, Any]) -> str:
        """Generate CSV report with key findings."""
        lines = []

        # Header
        lines.append("Eagle Eye AI - Intelligence Report")
        lines.append(f"Generated: {datetime.utcnow().isoformat()}")
        lines.append("")

        # Summary
        lines.append("WORKFLOW SUMMARY")
        lines.append(f"Workflow ID,{workflow_result.get('workflow_id', 'N/A')}")
        lines.append(f"Status,{workflow_result.get('status', 'N/A')}")
        lines.append("")

        # Key Findings
        summary = workflow_result.get("summary", {})
        lines.append("KEY FINDINGS")
        lines.append(f"Sources Discovered,{summary.get('total_sources_discovered', 0)}")
        lines.append(f"Entities Identified,{summary.get('entities_identified', 0)}")
        lines.append(f"Relationships Found,{summary.get('relationships_found', 0)}")
        lines.append(f"Timeline Events,{summary.get('timeline_events', 0)}")
        lines.append("")

        # Phase Results
        lines.append("PHASE RESULTS")
        phases = workflow_result.get("phases", {})
        for phase_name, phase_data in phases.items():
            if phase_data:
                lines.append(f"{phase_name},{phase_data.get('metadata', {}).get('status', 'N/A')}")

        return "\n".join(lines)

    def generate_text_report(self, workflow_result: Dict[str, Any]) -> str:
        """Generate human-readable text report."""
        lines = []

        # Header
        lines.append("=" * 80)
        lines.append("EAGLE EYE AI - INTELLIGENCE RESEARCH REPORT")
        lines.append("=" * 80)
        lines.append("")

        # Metadata
        lines.append("REPORT METADATA")
        lines.append(f"  Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')}")
        lines.append(f"  Workflow ID: {workflow_result.get('workflow_id', 'N/A')}")
        lines.append(f"  Status: {workflow_result.get('status', 'N/A')}")
        lines.append("")

        # Summary
        summary = workflow_result.get("summary", {})
        lines.append("RESEARCH SUMMARY")
        lines.append(f"  Total Sources: {summary.get('total_sources_discovered', 0)}")
        lines.append(f"  Entities Found: {summary.get('entities_identified', 0)}")
        lines.append(f"  Relationships: {summary.get('relationships_found', 0)}")
        lines.append(f"  Timeline Events: {summary.get('timeline_events', 0)}")
        lines.append("")

        # Phase Details
        phases = workflow_result.get("phases", {})

        # Discovery Phase
        if "discovery" in phases and phases["discovery"]:
            lines.append("DISCOVERY PHASE")
            discovery = phases["discovery"].get("metadata", {})
            lines.append(f"  Status: {discovery.get('status', 'N/A')}")
            lines.append(f"  Results Found: {discovery.get('results_found', 0)}")
            if "top_results" in discovery:
                lines.append("  Top Results:")
                for i, result in enumerate(discovery["top_results"][:5], 1):
                    lines.append(f"    {i}. {result.get('title', 'N/A')}")
                    lines.append(f"       Source: {result.get('source', 'N/A')}")
                    lines.append(f"       Relevance: {int(result.get('relevance', 0) * 100)}%")
            lines.append("")

        # Professional Phase
        if "professional_analysis" in phases and phases["professional_analysis"]:
            lines.append("PROFESSIONAL ANALYSIS")
            prof = phases["professional_analysis"].get("metadata", {})
            lines.append(f"  Status: {prof.get('status', 'N/A')}")
            if "summary" in prof:
                lines.append(f"  Summary: {prof['summary']}")
            if "profile" in prof:
                profile = prof["profile"]
                lines.append(f"  Name: {profile.get('name', 'N/A')}")
                lines.append(f"  Title: {profile.get('current_title', 'N/A')}")
                lines.append(f"  Company: {profile.get('current_company', 'N/A')}")
            lines.append("")

        # Timeline Phase
        if "timeline" in phases and phases["timeline"]:
            lines.append("TIMELINE ANALYSIS")
            timeline = phases["timeline"].get("metadata", {})
            lines.append(f"  Status: {timeline.get('status', 'N/A')}")
            lines.append(f"  Total Events: {timeline.get('total_events', 0)}")
            lines.append(f"  Timespan: {timeline.get('timespan_years', 0):.1f} years")
            if "milestones" in timeline:
                lines.append(f"  Milestones: {len(timeline['milestones'])}")
            if "gaps" in timeline:
                lines.append(f"  Timeline Gaps: {len(timeline['gaps'])}")
            lines.append("")

        # Correlation Phase
        if "correlation" in phases and phases["correlation"]:
            lines.append("RELATIONSHIP MAPPING")
            corr = phases["correlation"].get("metadata", {})
            lines.append(f"  Status: {corr.get('status', 'N/A')}")
            lines.append(f"  Relationships Found: {corr.get('relationships_found', 0)}")
            if "network_metrics" in corr:
                metrics = corr["network_metrics"]
                lines.append(f"  Network Nodes: {metrics.get('total_nodes', 0)}")
                lines.append(f"  Network Connections: {metrics.get('total_edges', 0)}")
                lines.append(f"  Network Density: {metrics.get('density', 0)*100:.1f}%")
            lines.append("")

        # Compliance Notice
        lines.append("=" * 80)
        lines.append("COMPLIANCE & AUTHORIZATION")
        lines.append("This report contains research conducted under strict legal and ethical guidelines.")
        lines.append("All sources are publicly available and all analysis is authorized.")
        lines.append("=" * 80)

        return "\n".join(lines)

    def generate_report(
        self, workflow_result: Dict[str, Any], format: str = "json"
    ) -> Dict[str, Any]:
        """Generate report in specified format."""
        try:
            if format == "json":
                content = self.generate_json_report(workflow_result)
                content_type = "application/json"
            elif format == "csv":
                content = self.generate_csv_report(workflow_result)
                content_type = "text/csv"
            elif format == "txt":
                content = self.generate_text_report(workflow_result)
                content_type = "text/plain"
            else:
                raise ValueError(f"Unsupported format: {format}")

            return {
                "status": "success",
                "format": format,
                "content": content,
                "content_type": content_type,
                "filename": f"eagle-eye-report-{datetime.utcnow().strftime('%Y%m%d-%H%M%S')}.{format}",
            }
        except Exception as e:
            logger.error(f"Report generation failed: {str(e)}")
            return {
                "status": "error",
                "error": str(e),
            }


report_generator = ReportGenerator()
