import React, { useEffect, useRef } from 'react'
import { useResearchStore } from '../lib/store'
import cytoscape from 'cytoscape'

export default function InteractiveNetworkGraph() {
  const store = useResearchStore()
  const containerRef = useRef<HTMLDivElement>(null)
  const cyInstance = useRef<any>(null)

  useEffect(() => {
    if (!containerRef.current || !store.activeWorkflow?.phases?.correlation) return

    const correlationData = store.activeWorkflow.phases.correlation.metadata
    if (!correlationData?.top_relationships) return

    // Build Cytoscape elements
    const elements: any[] = []
    const nodeIds = new Set<string>()

    // Add nodes
    correlationData.top_relationships.forEach((rel: any) => {
      if (!nodeIds.has(rel.entity_a)) {
        elements.push({
          data: { id: rel.entity_a, label: rel.entity_a },
          classes: 'entity-person',
        })
        nodeIds.add(rel.entity_a)
      }
      if (!nodeIds.has(rel.entity_b)) {
        elements.push({
          data: { id: rel.entity_b, label: rel.entity_b },
          classes: 'entity-company',
        })
        nodeIds.add(rel.entity_b)
      }
    })

    // Add edges
    correlationData.top_relationships.forEach((rel: any, idx: number) => {
      elements.push({
        data: {
          id: `edge-${idx}`,
          source: rel.entity_a,
          target: rel.entity_b,
          weight: rel.strength,
          label: rel.type,
        },
        classes: `relationship-${rel.type}`,
      })
    })

    // Initialize Cytoscape
    if (!cyInstance.current) {
      cyInstance.current = cytoscape({
        container: containerRef.current,
        elements,
        style: [
          {
            selector: 'node',
            style: {
              'background-color': '#0066ff',
              'label': 'data(label)',
              'text-valign': 'center',
              'text-halign': 'center',
              'width': '40px',
              'height': '40px',
              'font-size': '12px',
              'color': '#ffffff',
              'border-width': '2px',
              'border-color': '#00d9ff',
            },
          },
          {
            selector: 'node:selected',
            style: {
              'background-color': '#00d9ff',
              'border-color': '#00ff88',
              'border-width': '3px',
            },
          },
          {
            selector: 'edge',
            style: {
              'line-color': '#00d9ff',
              'target-arrow-color': '#0066ff',
              'target-arrow-shape': 'triangle',
              'curve-style': 'straight',
              'width': 'mapData(weight, 0, 1, 1, 3)',
              'opacity': 0.8,
            },
          },
          {
            selector: 'edge:selected',
            style: {
              'line-color': '#00ff88',
              'width': 3,
            },
          },
        ],
        layout: {
          name: 'cose',
          directed: true,
          animate: true,
          animationDuration: 500,
          nodeDimensionsIncludeLabels: true,
          avoidOverlap: true,
          avoidOverlapPadding: 20,
        },
      })

      // Add interaction
      cyInstance.current.on('tap', 'node', (evt: any) => {
        const node = evt.target
        store.setSelectedEntity(node.id())
      })

      cyInstance.current.on('tap', 'edge', (evt: any) => {
        const edge = evt.target
        store.setSelectedRelationship(edge.id())
      })
    } else {
      cyInstance.current.elements().remove()
      cyInstance.current.add(elements)
      cyInstance.current.layout({ name: 'cose' }).run()
    }
  }, [store.activeWorkflow])

  return (
    <div className="h-full relative">
      <div
        ref={containerRef}
        className="w-full h-full bg-gradient-to-br from-eagle-blue/5 to-eagle-purple/5 rounded"
      />

      {/* Legend */}
      <div className="absolute top-4 left-4 bg-black/60 backdrop-blur p-3 rounded text-xs space-y-2">
        <div className="font-semibold text-eagle-cyan mb-2">Legend</div>
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 bg-eagle-blue rounded border border-eagle-cyan" />
          <span>Entity</span>
        </div>
        <div className="flex items-center gap-2">
          <div className="w-6 h-0.5 bg-eagle-cyan" />
          <span>Relationship</span>
        </div>
      </div>

      {/* Stats */}
      <div className="absolute bottom-4 left-4 bg-black/60 backdrop-blur p-3 rounded text-xs space-y-1">
        <div className="text-eagle-cyan font-semibold">Network Stats</div>
        {store.activeWorkflow?.phases?.correlation?.metadata?.network_metrics && (
          <>
            <div>Entities: {store.activeWorkflow.phases.correlation.metadata.network_metrics.total_nodes}</div>
            <div>Connections: {store.activeWorkflow.phases.correlation.metadata.network_metrics.total_edges}</div>
          </>
        )}
      </div>

      {/* Selected Entity Info */}
      {store.selectedEntity && (
        <div className="absolute bottom-4 right-4 bg-eagle-blue/10 border border-eagle-blue/20 backdrop-blur p-4 rounded w-64 text-sm">
          <div className="font-semibold text-eagle-cyan mb-2">Selected Entity</div>
          <div className="text-gray-300">{store.selectedEntity}</div>
        </div>
      )}

      {/* Zoom Controls */}
      <div className="absolute top-4 right-4 space-y-2 bg-black/60 backdrop-blur rounded p-2">
        <button
          onClick={() => cyInstance.current?.zoom(cyInstance.current.zoom() * 1.2)}
          className="w-8 h-8 bg-eagle-blue/20 hover:bg-eagle-blue/40 rounded text-sm"
        >
          +
        </button>
        <button
          onClick={() => cyInstance.current?.zoom(cyInstance.current.zoom() / 1.2)}
          className="w-8 h-8 bg-eagle-blue/20 hover:bg-eagle-blue/40 rounded text-sm"
        >
          −
        </button>
        <button
          onClick={() => cyInstance.current?.fit()}
          className="w-8 h-8 bg-eagle-blue/20 hover:bg-eagle-blue/40 rounded text-xs"
        >
          ↔
        </button>
      </div>
    </div>
  )
}
