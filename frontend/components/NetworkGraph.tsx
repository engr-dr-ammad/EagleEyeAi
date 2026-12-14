import React from 'react'
import { useResearchStore } from '../lib/store'

export default function NetworkGraph() {
  const store = useResearchStore()

  if (!store.activeWorkflow?.phases?.correlation) {
    return (
      <div className="h-full p-6 flex items-center justify-center text-gray-400">
        <div className="text-center">
          <div className="text-lg mb-2">No Network Data</div>
          <div className="text-sm">Execute professional research to generate network analysis</div>
        </div>
      </div>
    )
  }

  const correlationData = store.activeWorkflow.phases.correlation.metadata

  return (
    <div className="h-full p-6 overflow-auto">
      <div className="space-y-6">
        {/* Network Overview */}
        <div className="grid grid-cols-3 gap-4">
          <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4">
            <div className="text-xs text-gray-400 mb-2">TOTAL ENTITIES</div>
            <div className="text-2xl font-bold text-eagle-cyan">
              {correlationData?.network_metrics?.total_nodes || 0}
            </div>
          </div>
          <div className="bg-eagle-green/5 border border-eagle-green/20 rounded p-4">
            <div className="text-xs text-gray-400 mb-2">RELATIONSHIPS</div>
            <div className="text-2xl font-bold text-eagle-green">
              {correlationData?.network_metrics?.total_edges || 0}
            </div>
          </div>
          <div className="bg-eagle-purple/5 border border-eagle-purple/20 rounded p-4">
            <div className="text-xs text-gray-400 mb-2">NETWORK DENSITY</div>
            <div className="text-2xl font-bold text-eagle-purple">
              {((correlationData?.network_metrics?.density || 0) * 100).toFixed(1)}%
            </div>
          </div>
        </div>

        {/* Top Relationships */}
        <div className="space-y-3">
          <div className="text-sm font-semibold text-eagle-cyan">▌ KEY RELATIONSHIPS</div>
          <div className="space-y-2">
            {correlationData?.top_relationships?.slice(0, 10).map((rel: any, idx: number) => (
              <div key={idx} className="evidence-card">
                <div className="flex items-center gap-2 mb-2">
                  <span className="font-semibold text-sm text-eagle-blue">{rel.entity_a}</span>
                  <span className="text-xs text-gray-400">◄→</span>
                  <span className="font-semibold text-sm text-eagle-blue">{rel.entity_b}</span>
                </div>
                <div className="flex items-center justify-between">
                  <div className="text-xs text-gray-400 capitalize">{rel.type}</div>
                  <div className="flex items-center gap-2">
                    <div className="text-xs text-gray-400">{rel.evidence_count} sources</div>
                    <div className="text-xs font-semibold text-eagle-green">
                      {Math.round(rel.strength * 100)}%
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Network Graph Placeholder */}
        <div className="network-container h-96 rounded bg-gradient-to-br from-eagle-blue/10 to-eagle-purple/10 flex items-center justify-center border border-eagle-blue/20">
          <div className="text-center text-gray-400">
            <div className="mb-4">◆ NETWORK VISUALIZATION ◆</div>
            <div className="text-sm">
              {store.activeWorkflow.summary.relationships_found > 0
                ? `${store.activeWorkflow.summary.relationships_found} relationships mapped`
                : 'Ready for visualization'}
            </div>
            <div className="text-xs mt-4 text-gray-500">
              Connect to Cytoscape.js for interactive graph
            </div>
          </div>
        </div>

        {/* Most Connected Entity */}
        {correlationData?.network_metrics?.most_connected_entity && (
          <div className="bg-eagle-orange/5 border border-eagle-orange/20 rounded p-4">
            <div className="text-xs text-gray-400 mb-2">MOST CONNECTED ENTITY</div>
            <div className="font-semibold text-eagle-orange">
              {correlationData.network_metrics.most_connected_entity}
            </div>
            <div className="text-xs text-gray-400 mt-2">
              Avg connections: {correlationData.network_metrics.avg_connections?.toFixed(1)} per entity
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
