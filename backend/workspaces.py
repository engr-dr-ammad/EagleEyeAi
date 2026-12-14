import logging
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

logger = logging.getLogger(__name__)


@dataclass
class WorkspaceSettings:
    """Workspace configuration."""
    max_concurrent_research: int = 5
    max_retention_days: int = 90
    enable_voice_commands: bool = True
    enable_reports: bool = True
    report_formats: List[str] = field(default_factory=lambda: ["json", "csv", "txt"])
    enable_neo4j_queries: bool = True
    enable_websocket_updates: bool = True


@dataclass
class Workspace:
    """Multi-workspace container for independent research environments."""
    workspace_id: str
    name: str
    owner_id: str
    description: str
    created_at: datetime
    settings: WorkspaceSettings
    members: List[str] = field(default_factory=list)
    research_history: List[Dict] = field(default_factory=list)
    max_research_count: int = 1000


class WorkspaceManager:
    """Manages multiple independent workspaces for teams and organizations."""

    def __init__(self):
        self.workspaces: Dict[str, Workspace] = {}
        self.default_workspace = self._create_default_workspace()

    def _create_default_workspace(self) -> Workspace:
        """Create default workspace for single-user setup."""
        workspace_id = str(uuid4())
        workspace = Workspace(
            workspace_id=workspace_id,
            name="Default Workspace",
            owner_id="system",
            description="Default workspace for standalone usage",
            created_at=datetime.utcnow(),
            settings=WorkspaceSettings(),
            members=["system"],
        )
        self.workspaces[workspace_id] = workspace
        logger.info(f"Created default workspace: {workspace_id}")
        return workspace

    def create_workspace(
        self,
        name: str,
        owner_id: str,
        description: str,
        settings: Optional[WorkspaceSettings] = None,
    ) -> Workspace:
        """Create new workspace."""
        workspace_id = str(uuid4())
        workspace = Workspace(
            workspace_id=workspace_id,
            name=name,
            owner_id=owner_id,
            description=description,
            created_at=datetime.utcnow(),
            settings=settings or WorkspaceSettings(),
            members=[owner_id],
        )
        self.workspaces[workspace_id] = workspace
        logger.info(f"Created workspace '{name}' owned by {owner_id}")
        return workspace

    def get_workspace(self, workspace_id: str) -> Optional[Workspace]:
        """Retrieve workspace by ID."""
        return self.workspaces.get(workspace_id)

    def list_workspaces(self, owner_id: Optional[str] = None) -> List[Workspace]:
        """List workspaces, optionally filtered by owner."""
        if owner_id:
            return [
                ws for ws in self.workspaces.values()
                if ws.owner_id == owner_id
            ]
        return list(self.workspaces.values())

    def add_member(self, workspace_id: str, member_id: str) -> bool:
        """Add member to workspace."""
        workspace = self.get_workspace(workspace_id)
        if not workspace:
            logger.error(f"Workspace not found: {workspace_id}")
            return False

        if member_id not in workspace.members:
            workspace.members.append(member_id)
            logger.info(f"Added {member_id} to workspace {workspace_id}")
            return True

        return False

    def remove_member(self, workspace_id: str, member_id: str) -> bool:
        """Remove member from workspace."""
        workspace = self.get_workspace(workspace_id)
        if not workspace:
            logger.error(f"Workspace not found: {workspace_id}")
            return False

        if member_id in workspace.members:
            workspace.members.remove(member_id)
            logger.info(f"Removed {member_id} from workspace {workspace_id}")
            return True

        return False

    def add_research_to_workspace(
        self, workspace_id: str, research_result: Dict
    ) -> bool:
        """Add research result to workspace history."""
        workspace = self.get_workspace(workspace_id)
        if not workspace:
            logger.error(f"Workspace not found: {workspace_id}")
            return False

        if len(workspace.research_history) >= workspace.max_research_count:
            # Remove oldest research
            workspace.research_history.pop(0)

        workspace.research_history.append({
            "timestamp": datetime.utcnow().isoformat(),
            "result": research_result,
        })
        logger.info(f"Added research to workspace {workspace_id}")
        return True

    def get_workspace_research_history(self, workspace_id: str) -> List[Dict]:
        """Get research history for workspace."""
        workspace = self.get_workspace(workspace_id)
        if not workspace:
            return []
        return workspace.research_history

    def update_workspace_settings(
        self, workspace_id: str, settings: WorkspaceSettings
    ) -> bool:
        """Update workspace settings."""
        workspace = self.get_workspace(workspace_id)
        if not workspace:
            logger.error(f"Workspace not found: {workspace_id}")
            return False

        workspace.settings = settings
        logger.info(f"Updated settings for workspace {workspace_id}")
        return True

    def get_workspace_status(self, workspace_id: str) -> Dict:
        """Get workspace status and statistics."""
        workspace = self.get_workspace(workspace_id)
        if not workspace:
            return {"error": "Workspace not found"}

        return {
            "workspace_id": workspace.workspace_id,
            "name": workspace.name,
            "owner_id": workspace.owner_id,
            "members": len(workspace.members),
            "research_count": len(workspace.research_history),
            "created_at": workspace.created_at.isoformat(),
            "settings": {
                "max_concurrent_research": workspace.settings.max_concurrent_research,
                "max_retention_days": workspace.settings.max_retention_days,
                "voice_commands_enabled": workspace.settings.enable_voice_commands,
                "reports_enabled": workspace.settings.enable_reports,
                "neo4j_queries_enabled": workspace.settings.enable_neo4j_queries,
                "websocket_updates_enabled": workspace.settings.enable_websocket_updates,
            },
        }

    def delete_workspace(self, workspace_id: str) -> bool:
        """Delete workspace (with safety checks)."""
        workspace = self.get_workspace(workspace_id)
        if not workspace:
            logger.error(f"Workspace not found: {workspace_id}")
            return False

        if workspace_id == self.default_workspace.workspace_id:
            logger.error("Cannot delete default workspace")
            return False

        del self.workspaces[workspace_id]
        logger.info(f"Deleted workspace {workspace_id}")
        return True


# Global workspace manager instance
workspace_manager = WorkspaceManager()
