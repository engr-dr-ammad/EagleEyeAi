import React from 'react'
import { useResearchStore } from '../lib/store'

export default function ResearchPanel() {
  const store = useResearchStore()

  if (!store.activeWorkflow) {
    return (
      <div className="h-full p-6 flex items-center justify-center text-gray-400">
        <div className="text-center">
          <div className="text-lg mb-2">No Active Research</div>
          <div className="text-sm">Execute a research workflow from the Command Centre</div>
        </div>
      </div>
    )
  }

  const phases = store.activeWorkflow.phases || {}
  const selectedPhase = phases[store.selectedPhase]

  return (
    <div className="h-full p-6 overflow-auto space-y-4">
      {/* Phase Tabs */}
      <div className="flex gap-2 overflow-x-auto pb-4 border-b border-eagle-blue/20">
        {Object.entries(phases).map(([phaseName, phaseData]: [string, any]) => (
          <button
            key={phaseName}
            onClick={() => store.setSelectedPhase(phaseName)}
            className={`px-3 py-2 text-xs whitespace-nowrap rounded transition ${
              store.selectedPhase === phaseName
                ? 'bg-eagle-blue/30 text-eagle-cyan border border-eagle-blue'
                : 'bg-eagle-blue/10 text-gray-400 hover:bg-eagle-blue/20'
            }`}
          >
            {phaseName.replace('_', ' ').toUpperCase()}
          </button>
        ))}
      </div>

      {/* Phase Details */}
      {selectedPhase && (
        <div className="space-y-4">
          {/* Status */}
          <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4">
            <div className="flex items-center justify-between mb-3">
              <span className="text-sm font-semibold text-eagle-cyan">▌ STATUS</span>
              <span
                className={`px-2 py-1 rounded text-xs font-semibold ${
                  selectedPhase?.metadata?.status === 'SUCCESS'
                    ? 'bg-eagle-green/20 text-eagle-green'
                    : selectedPhase?.metadata?.status === 'REJECTED'
                    ? 'bg-eagle-orange/20 text-eagle-orange'
                    : 'bg-eagle-blue/20 text-eagle-blue'
                }`}
              >
                {selectedPhase?.metadata?.status || 'UNKNOWN'}
              </span>
            </div>
            <div className="text-xs text-gray-400">{selectedPhase?.content}</div>
          </div>

          {/* Results */}
          {selectedPhase?.metadata?.results_found > 0 && (
            <div className="space-y-3">
              <div className="text-sm font-semibold text-eagle-cyan">▌ TOP RESULTS</div>
              <div className="space-y-2">
                {selectedPhase?.metadata?.top_results?.slice(0, 5).map((result: any, idx: number) => (
                  <div key={idx} className="evidence-card">
                    <div className="font-semibold text-sm text-eagle-blue mb-1 truncate">
                      {result.title}
                    </div>
                    <div className="text-xs text-gray-400 mb-2 line-clamp-2">
                      {result.snippet}
                    </div>
                    <div className="flex items-center justify-between">
                      <div className="text-xs text-gray-500">{result.source}</div>
                      <div className={`text-xs px-2 py-1 rounded ${
                        result.relevance > 0.8
                          ? 'confidence-high'
                          : result.relevance > 0.5
                          ? 'confidence-medium'
                          : 'confidence-low'
                      }`}>
                        {Math.round(result.relevance * 100)}%
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Profile Data */}
          {selectedPhase?.metadata?.profile && (
            <div className="space-y-3">
              <div className="text-sm font-semibold text-eagle-cyan">▌ PROFILE</div>
              <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4 space-y-2">
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Name:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.profile?.name}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Title:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.profile?.current_title}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Company:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.profile?.current_company}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Location:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.profile?.location}</span>
                </div>
              </div>
            </div>
          )}

          {/* Career Analysis */}
          {selectedPhase?.metadata?.career_analysis && (
            <div className="space-y-3">
              <div className="text-sm font-semibold text-eagle-cyan">▌ CAREER ANALYSIS</div>
              <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4 space-y-2">
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Stage:</span>
                  <span className="text-xs font-semibold text-eagle-cyan">{selectedPhase?.metadata?.career_analysis?.career_stage}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Experience:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.career_analysis?.total_years_experience?.toFixed(1)} yrs</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Positions:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.career_analysis?.positions_held}</span>
                </div>
              </div>
            </div>
          )}

          {/* Network Metrics */}
          {selectedPhase?.metadata?.network_metrics && (
            <div className="space-y-3">
              <div className="text-sm font-semibold text-eagle-cyan">▌ NETWORK METRICS</div>
              <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4 space-y-2">
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Nodes:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.network_metrics?.total_nodes}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Connections:</span>
                  <span className="text-xs font-semibold">{selectedPhase?.metadata?.network_metrics?.total_edges}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-xs text-gray-400">Density:</span>
                  <span className="text-xs font-semibold">{(selectedPhase?.metadata?.network_metrics?.density * 100).toFixed(1)}%</span>
                </div>
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  )
}
