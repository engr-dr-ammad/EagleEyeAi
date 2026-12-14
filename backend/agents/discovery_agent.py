import logging
from typing import Optional, List, Dict, Any
from datetime import datetime
from dataclasses import dataclass, field

from .base import BaseAgent, AgentMessage, ResearchContext

logger = logging.getLogger(__name__)


@dataclass
class SourceResult:
    source: str
    title: str
    url: str
    snippet: str
    published_date: Optional[str] = None
    relevance_score: float = 0.8
    metadata: Dict[str, Any] = field(default_factory=dict)


class DiscoveryAgent(BaseAgent):
    """
    Searches authorized public information sources.
    Discovers relevant professional and business information from:
    - Google Search (public results)
    - LinkedIn (public profiles)
    - News databases
    - Company registries
    - Academic publications
    - Patent databases
    """

    def __init__(self):
        super().__init__("discovery-agent", "Discovery Agent")
        self.supported_sources = [
            "google_search",
            "linkedin_public",
            "news_api",
            "company_registry",
            "academic_publications",
            "patent_database",
        ]
        self.results_cache: Dict[str, List[SourceResult]] = {}

    async def process(self, context: ResearchContext) -> AgentMessage:
        """Execute discovery searches across multiple sources."""
        is_valid, error_msg = await self.validate_input(context)
        if not is_valid:
            return self._error_message(error_msg)

        logger.info(f"Starting discovery for: {context.query}")

        # Parse query intent
        search_strategy = self._determine_search_strategy(context.query, context.purpose)

        # Execute searches
        all_results = []
        for source_config in search_strategy["sources"]:
            results = await self._search_source(
                source_config["name"],
                context.query,
                source_config.get("params", {}),
            )
            all_results.extend(results)

        if not all_results:
            return self._no_results_message(context.query)

        # Rank and deduplicate results
        ranked_results = self._rank_results(all_results, context.query)

        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✓ DISCOVERY COMPLETE - Found {len(ranked_results)} results across {len(search_strategy['sources'])} sources",
            metadata={
                "status": "SUCCESS",
                "query": context.query,
                "sources_searched": [s["name"] for s in search_strategy["sources"]],
                "results_found": len(ranked_results),
                "top_results": [
                    {
                        "source": r.source,
                        "title": r.title,
                        "url": r.url,
                        "relevance": r.relevance_score,
                        "snippet": r.snippet[:200],
                    }
                    for r in ranked_results[:10]
                ],
                "results": ranked_results,
            },
        )
        self.add_message(message)
        return message

    def _determine_search_strategy(
        self, query: str, purpose: str
    ) -> Dict[str, Any]:
        """Determine which sources to search based on query type."""
        query_lower = query.lower()
        strategy = {"sources": []}

        # Professional background research
        if "professional" in purpose or any(
            term in query_lower
            for term in ["background", "career", "experience", "profile"]
        ):
            strategy["sources"] = [
                {"name": "linkedin_public", "params": {"query": query}},
                {"name": "google_search", "params": {"query": query, "type": "people"}},
                {"name": "news_api", "params": {"query": query}},
            ]

        # Business/corporate intelligence
        elif "business" in purpose or any(
            term in query_lower
            for term in ["company", "corporation", "business", "organization"]
        ):
            strategy["sources"] = [
                {"name": "company_registry", "params": {"query": query}},
                {"name": "google_search", "params": {"query": query, "type": "company"}},
                {"name": "news_api", "params": {"query": query}},
            ]

        # Academic research
        elif "academic" in purpose:
            strategy["sources"] = [
                {"name": "academic_publications", "params": {"query": query}},
                {"name": "google_search", "params": {"query": query, "type": "scholar"}},
            ]

        # Default multi-source strategy
        else:
            strategy["sources"] = [
                {"name": "google_search", "params": {"query": query}},
                {"name": "news_api", "params": {"query": query}},
            ]

        return strategy

    async def _search_source(
        self, source_name: str, query: str, params: Dict[str, Any]
    ) -> List[SourceResult]:
        """Execute search on specific source."""
        logger.info(f"Searching {source_name} for: {query}")

        # Mock implementations - in production, integrate real APIs
        if source_name == "google_search":
            return self._mock_google_search(query, params)
        elif source_name == "linkedin_public":
            return self._mock_linkedin_search(query, params)
        elif source_name == "news_api":
            return self._mock_news_search(query, params)
        elif source_name == "company_registry":
            return self._mock_company_registry_search(query, params)
        elif source_name == "academic_publications":
            return self._mock_academic_search(query, params)
        elif source_name == "patent_database":
            return self._mock_patent_search(query, params)

        return []

    def _mock_google_search(self, query: str, params: Dict) -> List[SourceResult]:
        """Mock Google Search results."""
        return [
            SourceResult(
                source="Google Search",
                title=f"Professional profile and information about {query}",
                url=f"https://example.com/search?q={query}",
                snippet=f"This is a professional profile result for {query} with public information...",
                relevance_score=0.95,
            ),
            SourceResult(
                source="Google Search",
                title=f"News and updates related to {query}",
                url=f"https://example.com/news?q={query}",
                snippet=f"Recent news and public updates about {query}...",
                published_date=datetime.utcnow().isoformat(),
                relevance_score=0.85,
            ),
        ]

    def _mock_linkedin_search(self, query: str, params: Dict) -> List[SourceResult]:
        """Mock LinkedIn public profile search."""
        return [
            SourceResult(
                source="LinkedIn",
                title=f"LinkedIn Public Profile - {query}",
                url=f"https://linkedin.com/in/{query.replace(' ', '-').lower()}",
                snippet=f"Public professional profile information for {query} on LinkedIn...",
                relevance_score=0.9,
                metadata={"profile_type": "professional"},
            ),
        ]

    def _mock_news_search(self, query: str, params: Dict) -> List[SourceResult]:
        """Mock news API results."""
        return [
            SourceResult(
                source="News API",
                title=f"{query} in the news",
                url=f"https://news.example.com/{query.replace(' ', '-')}",
                snippet=f"Recent news coverage mentioning {query}...",
                published_date=datetime.utcnow().isoformat(),
                relevance_score=0.8,
            ),
        ]

    def _mock_company_registry_search(self, query: str, params: Dict) -> List[SourceResult]:
        """Mock company registry search."""
        return [
            SourceResult(
                source="Company Registry",
                title=f"Company Registration - {query}",
                url=f"https://registry.example.com/company/{query.replace(' ', '-')}",
                snippet=f"Official registration and business information for {query}...",
                relevance_score=0.85,
                metadata={"registration_type": "business"},
            ),
        ]

    def _mock_academic_search(self, query: str, params: Dict) -> List[SourceResult]:
        """Mock academic publication search."""
        return [
            SourceResult(
                source="Academic Database",
                title=f"Research: {query}",
                url=f"https://scholar.example.com/{query.replace(' ', '-')}",
                snippet=f"Academic publications and research related to {query}...",
                published_date=datetime.utcnow().isoformat(),
                relevance_score=0.8,
            ),
        ]

    def _mock_patent_search(self, query: str, params: Dict) -> List[SourceResult]:
        """Mock patent database search."""
        return [
            SourceResult(
                source="Patent Database",
                title=f"Patents related to {query}",
                url=f"https://patents.example.com/search?q={query}",
                snippet=f"Patent filings and intellectual property related to {query}...",
                relevance_score=0.75,
            ),
        ]

    def _rank_results(
        self, results: List[SourceResult], query: str
    ) -> List[SourceResult]:
        """Rank results by relevance."""
        # Sort by relevance score
        ranked = sorted(results, key=lambda r: r.relevance_score, reverse=True)
        return ranked

    def _error_message(self, error: str) -> AgentMessage:
        """Generate error message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"✗ DISCOVERY FAILED - {error}",
            metadata={"status": "ERROR", "error": error},
        )
        self.add_message(message)
        return message

    def _no_results_message(self, query: str) -> AgentMessage:
        """Generate no results message."""
        message = AgentMessage(
            agent_id=self.agent_id,
            content=f"⊘ DISCOVERY COMPLETE - No results found for: {query}",
            metadata={
                "status": "SUCCESS",
                "results_found": 0,
                "query": query,
            },
        )
        self.add_message(message)
        return message

    def get_cached_results(self, query: str) -> Optional[List[SourceResult]]:
        """Retrieve cached results if available."""
        return self.results_cache.get(query)
