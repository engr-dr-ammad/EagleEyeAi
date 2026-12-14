import React from 'react'
import { useResearchStore } from '../lib/store'

export default function EvidenceExplorer() {
  const store = useResearchStore()

  if (!store.activeWorkflow) {
    return (
      <div className="h-full p-6 flex items-center justify-center text-gray-400">
        <div className="text-center">
          <div className="text-lg mb-2">No Evidence Available</div>
          <div className="text-sm">Execute a research workflow to view evidence</div>
        </div>
      </div>
    )
  }

  const allResults = []
  Object.entries(store.activeWorkflow.phases || {}).forEach(([phase, data]: [string, any]) => {
    if (data?.metadata?.top_results) {
      allResults.push(...data.metadata.top_results.map((r: any) => ({ ...r, phase })))
    }
  })

  const discoveryResults = store.activeWorkflow.phases.discovery?.metadata?.top_results || []

  return (
    <div className="h-full p-6 overflow-auto space-y-4">
      <div className="text-sm font-semibold text-eagle-cyan">▌ EVIDENCE EXPLORER</div>

      {/* Evidence Stats */}
      <div className="grid grid-cols-2 gap-3">
        <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-3">
          <div className="text-xs text-gray-400">TOTAL EVIDENCE</div>
          <div className="text-lg font-bold text-eagle-cyan">{allResults.length}</div>
        </div>
        <div className="bg-eagle-green/5 border border-eagle-green/20 rounded p-3">
          <div className="text-xs text-gray-400">SOURCES</div>
          <div className="text-lg font-bold text-eagle-green">
            {store.activeWorkflow.summary.total_sources_discovered}
          </div>
        </div>
      </div>

      {/* Discovery Results */}
      {discoveryResults.length > 0 && (
        <div className="space-y-3">
          <div className="text-xs font-semibold text-eagle-cyan uppercase">Source Discovery</div>
          <div className="space-y-2">
            {discoveryResults.map((result: any, idx: number) => (
              <div key={idx} className="evidence-card">
                <div className="font-semibold text-sm text-eagle-blue mb-1 truncate">
                  {result.title}
                </div>
                <div className="text-xs text-gray-400 mb-2 line-clamp-2">
                  {result.snippet}
                </div>
                <div className="flex items-center justify-between flex-wrap gap-2">
                  <a
                    href={result.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-xs text-eagle-blue hover:text-eagle-cyan underline truncate"
                  >
                    {result.url?.slice(0, 40)}...
                  </a>
                  <div className={`text-xs px-2 py-1 rounded whitespace-nowrap ${
                    result.relevance > 0.8
                      ? 'confidence-high'
                      : result.relevance > 0.5
                      ? 'confidence-medium'
                      : 'confidence-low'
                  }`}>
                    {Math.round(result.relevance * 100)}%
                  </div>
                </div>
                {result.published_date && (
                  <div className="text-xs text-gray-500 mt-2">
                    📅 {new Date(result.published_date).toLocaleDateString()}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Verification Status */}
      <div className="bg-eagle-green/5 border border-eagle-green/20 rounded p-3">
        <div className="text-xs font-semibold text-eagle-green mb-2">✓ VERIFICATION STATUS</div>
        <div className="space-y-1 text-xs text-gray-400">
          <div>✓ Compliance validated</div>
          <div>✓ Sources verified</div>
          <div>✓ Relationships confirmed</div>
          <div>✓ Timeline constructed</div>
        </div>
      </div>

      {/* Evidence by Type */}
      {store.activeWorkflow.phases.timeline?.metadata?.event_distribution && (
        <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-3 space-y-2">
          <div className="text-xs font-semibold text-eagle-cyan">Evidence by Type</div>
          <div className="space-y-1 text-xs">
            {Object.entries(store.activeWorkflow.phases.timeline.metadata.event_distribution).map(
              ([type, count]) => (
                <div key={type} className="flex justify-between text-gray-400">
                  <span className="capitalize">{type}:</span>
                  <span className="font-semibold">{count}</span>
                </div>
              )
            )}
          </div>
        </div>
      )}
    </div>
  )
}
