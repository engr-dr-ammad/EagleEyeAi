import React, { useState, useEffect } from 'react'
import { useResearchStore } from '../lib/store'
import { eagleEyeAPI } from '../lib/api'

export default function StatusBar() {
  const store = useResearchStore()
  const [agentStatus, setAgentStatus] = useState<any>(null)

  useEffect(() => {
    const checkStatus = async () => {
      try {
        const status = await eagleEyeAPI.getAgentStatus()
        setAgentStatus(status)
      } catch (error) {
        console.error('Status check failed:', error)
      }
    }

    checkStatus()
    const interval = setInterval(checkStatus, 10000)
    return () => clearInterval(interval)
  }, [])

  return (
    <footer className="border-t border-eagle-blue/20 bg-black/40 backdrop-blur px-6 py-3">
      <div className="flex items-center justify-between text-xs text-gray-400">
        <div className="flex items-center gap-6">
          <div className="flex items-center gap-2">
            <span>🔧 Agents:</span>
            <span className="font-semibold text-eagle-cyan">{agentStatus?.agents?.length || 0}/6</span>
          </div>
          <div className="flex items-center gap-2">
            <span>📋 Workflows:</span>
            <span className="font-semibold text-eagle-cyan">
              {store.researchHistory.length}
            </span>
          </div>
          <div className="flex items-center gap-2">
            <span>⚙ Status:</span>
            <span className="text-eagle-green">ONLINE</span>
          </div>
        </div>

        <div className="text-xs">
          Eagle Eye AI v2.0 — Phase 3 Dashboard
        </div>

        <div className="flex items-center gap-2">
          <span>🕐</span>
          <span>{new Date().toLocaleTimeString()}</span>
        </div>
      </div>
    </footer>
  )
}
