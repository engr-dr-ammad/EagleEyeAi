import React, { useState, useEffect } from 'react'
import Head from 'next/head'
import { useResearchStore } from '../lib/store'
import { eagleEyeAPI } from '../lib/api'
import CommandCenter from '../components/CommandCenter'
import ResearchPanel from '../components/ResearchPanel'
import NetworkGraph from '../components/NetworkGraph'
import Timeline from '../components/Timeline'
import EvidenceExplorer from '../components/EvidenceExplorer'
import StatusBar from '../components/StatusBar'

export default function Dashboard() {
  const store = useResearchStore()
  const [activeTab, setActiveTab] = useState<'command' | 'results' | 'network' | 'timeline' | 'evidence'>('command')
  const [systemStatus, setSystemStatus] = useState<any>(null)

  useEffect(() => {
    // Check system health on load
    const checkHealth = async () => {
      try {
        const status = await eagleEyeAPI.getHealth()
        setSystemStatus(status)
      } catch (error) {
        console.error('System health check failed:', error)
      }
    }
    checkHealth()
  }, [])

  return (
    <>
      <Head>
        <title>Eagle Eye AI - Intelligence Command Centre</title>
        <meta name="description" content="Autonomous intelligence research platform" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </Head>

      <div className="command-center w-full h-screen flex flex-col bg-gradient-to-br from-eagle-darker via-eagle-dark to-eagle-dark text-eagle-cyan overflow-hidden">
        {/* Header */}
        <header className="border-b border-eagle-blue/20 px-6 py-4 flex items-center justify-between bg-black/40 backdrop-blur">
          <div className="flex items-center gap-4">
            <div className="text-2xl font-bold glow-blue">
              ▌ EAGLE EYE
            </div>
            <div className="text-sm text-gray-400">
              Autonomous Intelligence Platform
            </div>
          </div>
          <div className="flex items-center gap-4 text-xs">
            <div className={`flex items-center gap-1 ${systemStatus?.status === 'healthy' ? 'text-green-400' : 'text-orange-400'}`}>
              <div className={`w-2 h-2 rounded-full ${systemStatus?.status === 'healthy' ? 'bg-green-400 pulse-active' : 'bg-orange-400'}`} />
              {systemStatus?.status === 'healthy' ? 'SYSTEM ONLINE' : 'SYSTEM CHECKING'}
            </div>
          </div>
        </header>

        {/* Main Content */}
        <div className="flex-1 flex overflow-hidden">
          {/* Left Panel - Command/Results */}
          <div className="w-1/3 border-r border-eagle-blue/20 overflow-auto">
            {activeTab === 'command' && <CommandCenter />}
            {activeTab === 'results' && <ResearchPanel />}
            {activeTab === 'evidence' && <EvidenceExplorer />}
          </div>

          {/* Center Panel - Main Visualization */}
          <div className="flex-1 flex flex-col border-r border-eagle-blue/20 overflow-auto">
            {activeTab === 'network' && <NetworkGraph />}
            {activeTab === 'timeline' && <Timeline />}
            {activeTab === 'results' && (
              <div className="p-6 flex items-center justify-center h-full">
                <div className="text-center text-gray-400">
                  <div className="mb-4">Select a phase to view details</div>
                  {store.activeWorkflow && (
                    <div className="text-sm grid grid-cols-2 gap-4 mt-6">
                      {Object.entries(store.activeWorkflow.phases || {}).map(([phase, data]) => (
                        <button
                          key={phase}
                          onClick={() => {
                            setActiveTab('results')
                            store.setSelectedPhase(phase)
                          }}
                          className="p-3 bg-eagle-blue/10 hover:bg-eagle-blue/20 border border-eagle-blue/20 rounded text-left transition"
                        >
                          <div className="font-semibold capitalize text-eagle-cyan">{phase.replace('_', ' ')}</div>
                          {data?.metadata?.status && (
                            <div className="text-xs mt-1 text-gray-400">{data.metadata.status}</div>
                          )}
                        </button>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* Right Sidebar - Info Panel */}
          <div className="w-80 border-l border-eagle-blue/20 overflow-auto p-4 bg-black/20 backdrop-blur">
            <div className="space-y-4">
              <div>
                <h3 className="text-sm font-semibold text-eagle-cyan mb-2">▌ ACTIVE WORKFLOW</h3>
                {store.activeWorkflow ? (
                  <div className="text-xs space-y-1 bg-eagle-blue/5 p-3 rounded border border-eagle-blue/10">
                    <div>ID: {store.activeWorkflow.workflow_id.slice(0, 20)}...</div>
                    <div>Status: <span className="text-eagle-green">{store.activeWorkflow.status}</span></div>
                    <div>Time: {new Date(store.activeWorkflow.timestamp).toLocaleTimeString()}</div>
                  </div>
                ) : (
                  <div className="text-gray-500 text-xs">No active workflow</div>
                )}
              </div>

              <div>
                <h3 className="text-sm font-semibold text-eagle-cyan mb-2">▌ SUMMARY</h3>
                {store.activeWorkflow?.summary ? (
                  <div className="text-xs space-y-1 bg-eagle-blue/5 p-3 rounded border border-eagle-blue/10">
                    <div>Sources: <span className="text-eagle-orange">{store.activeWorkflow.summary.total_sources_discovered}</span></div>
                    <div>Entities: <span className="text-eagle-orange">{store.activeWorkflow.summary.entities_identified}</span></div>
                    <div>Relations: <span className="text-eagle-orange">{store.activeWorkflow.summary.relationships_found}</span></div>
                    <div>Events: <span className="text-eagle-orange">{store.activeWorkflow.summary.timeline_events}</span></div>
                  </div>
                ) : (
                  <div className="text-gray-500 text-xs">Execute a research workflow to see results</div>
                )}
              </div>

              <div>
                <h3 className="text-sm font-semibold text-eagle-cyan mb-2">▌ QUICK ACTIONS</h3>
                <div className="space-y-2">
                  <button
                    onClick={() => store.clearHistory()}
                    className="w-full px-3 py-2 text-xs bg-eagle-purple/20 hover:bg-eagle-purple/40 border border-eagle-purple/30 rounded transition"
                  >
                    Clear History
                  </button>
                  <button
                    onClick={() => store.activeWorkflow && console.log('Export:', store.activeWorkflow)}
                    className="w-full px-3 py-2 text-xs bg-eagle-green/20 hover:bg-eagle-green/40 border border-eagle-green/30 rounded transition text-eagle-green disabled:opacity-50"
                    disabled={!store.activeWorkflow}
                  >
                    Export Report
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Tab Navigation */}
        <div className="border-t border-eagle-blue/20 bg-black/40 backdrop-blur px-6 py-3 flex gap-4 overflow-x-auto">
          {[
            { id: 'command', label: '▌ COMMAND', icon: '⌘' },
            { id: 'results', label: '▌ RESULTS', icon: '📊' },
            { id: 'network', label: '▌ NETWORK', icon: '🔗' },
            { id: 'timeline', label: '▌ TIMELINE', icon: '📅' },
            { id: 'evidence', label: '▌ EVIDENCE', icon: '🔍' },
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id as any)}
              className={`px-4 py-2 text-sm transition whitespace-nowrap ${
                activeTab === tab.id
                  ? 'text-eagle-cyan bg-eagle-blue/20 border-b-2 border-eagle-blue'
                  : 'text-gray-400 hover:text-eagle-cyan'
              }`}
            >
              {tab.icon} {tab.label}
            </button>
          ))}
        </div>

        {/* Status Bar */}
        <StatusBar />
      </div>
    </>
  )
}
