import React, { useState } from 'react'
import { useResearchStore } from '../lib/store'
import { eagleEyeAPI } from '../lib/api'
import { AuthContext } from '../lib/store'

export default function CommandCenter() {
  const store = useResearchStore()
  const [workflowType, setWorkflowType] = useState<'professional' | 'business' | 'quick'>('professional')
  const [authForm, setAuthForm] = useState<Partial<AuthContext>>({
    purpose: 'professional_background',
    requestor_id: 'analyst_001',
    requestor_organization: 'Eagle Eye Corp',
    justified_target: '',
    justification: 'Authorized intelligence research',
    documented_lawful_basis: 'Professional research authorization',
  })

  const handleInputChange = (field: string, value: string) => {
    setAuthForm((prev) => ({ ...prev, [field]: value }))
  }

  const handleExecuteResearch = async () => {
    if (!store.currentQuery.trim()) {
      alert('Please enter a research query')
      return
    }

    store.setIsLoading(true)

    try {
      const request = {
        query: store.currentQuery,
        authorization: {
          ...authForm,
          authorized_target: store.currentQuery,
        } as AuthContext,
      }

      let result
      if (workflowType === 'professional') {
        result = await eagleEyeAPI.executeProfessionalResearch(request)
      } else if (workflowType === 'business') {
        result = await eagleEyeAPI.executeBusinessIntelligence(request)
      } else {
        result = await eagleEyeAPI.executeQuickSearch(request)
      }

      store.addResearchResult(result)
    } catch (error) {
      console.error('Research execution failed:', error)
      alert('Research execution failed. Check console for details.')
    } finally {
      store.setIsLoading(false)
    }
  }

  return (
    <div className="h-full p-6 overflow-auto space-y-6">
      {/* System Status */}
      <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4 space-y-2">
        <div className="flex items-center gap-2">
          <div className="w-2 h-2 bg-eagle-green rounded-full pulse-active" />
          <span className="text-sm text-eagle-green">SYSTEM READY</span>
        </div>
        <div className="text-xs text-gray-400">
          Eagle Eye AI - Autonomous Intelligence Platform v2.0
        </div>
      </div>

      {/* Research Query */}
      <div className="space-y-3">
        <label className="text-sm font-semibold text-eagle-cyan">▌ RESEARCH QUERY</label>
        <input
          type="text"
          value={store.currentQuery}
          onChange={(e) => store.setCurrentQuery(e.target.value)}
          placeholder="Enter subject name or organization..."
          className="w-full terminal-input px-3 py-2 rounded"
          onKeyPress={(e) => {
            if (e.key === 'Enter') handleExecuteResearch()
          }}
        />
        <div className="text-xs text-gray-400">
          Target: {store.currentQuery || 'None specified'}
        </div>
      </div>

      {/* Workflow Type Selection */}
      <div className="space-y-3">
        <label className="text-sm font-semibold text-eagle-cyan">▌ WORKFLOW TYPE</label>
        <div className="space-y-2">
          {[
            { id: 'professional', label: 'Professional Background', desc: '6-stage comprehensive analysis' },
            { id: 'business', label: 'Business Intelligence', desc: '3-stage business focus' },
            { id: 'quick', label: 'Quick Search', desc: '2-stage lightweight search' },
          ].map((wf) => (
            <label key={wf.id} className="flex items-start gap-3 p-3 cursor-pointer hover:bg-eagle-blue/10 rounded transition">
              <input
                type="radio"
                name="workflow"
                value={wf.id}
                checked={workflowType === wf.id}
                onChange={(e) => setWorkflowType(e.target.value as any)}
                className="mt-1"
              />
              <div>
                <div className="text-sm font-medium">{wf.label}</div>
                <div className="text-xs text-gray-400">{wf.desc}</div>
              </div>
            </label>
          ))}
        </div>
      </div>

      {/* Authorization Context */}
      <div className="space-y-3">
        <label className="text-sm font-semibold text-eagle-cyan">▌ AUTHORIZATION</label>
        <div className="space-y-2">
          <input
            type="text"
            placeholder="Requestor ID"
            value={authForm.requestor_id || ''}
            onChange={(e) => handleInputChange('requestor_id', e.target.value)}
            className="w-full terminal-input px-3 py-2 rounded text-xs"
          />
          <input
            type="text"
            placeholder="Organization"
            value={authForm.requestor_organization || ''}
            onChange={(e) => handleInputChange('requestor_organization', e.target.value)}
            className="w-full terminal-input px-3 py-2 rounded text-xs"
          />
          <textarea
            placeholder="Justification for research..."
            value={authForm.justification || ''}
            onChange={(e) => handleInputChange('justification', e.target.value)}
            className="w-full terminal-input px-3 py-2 rounded text-xs h-16 resize-none"
          />
          <textarea
            placeholder="Documented lawful basis..."
            value={authForm.documented_lawful_basis || ''}
            onChange={(e) => handleInputChange('documented_lawful_basis', e.target.value)}
            className="w-full terminal-input px-3 py-2 rounded text-xs h-16 resize-none"
          />
        </div>
      </div>

      {/* Execute Button */}
      <button
        onClick={handleExecuteResearch}
        disabled={store.isLoading || !store.currentQuery.trim()}
        className="w-full px-4 py-3 bg-gradient-to-r from-eagle-blue to-eagle-cyan text-black font-bold rounded hover:shadow-lg hover:shadow-eagle-blue/50 transition disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {store.isLoading ? (
          <span className="flex items-center justify-center gap-2">
            <div className="loading-spinner" />
            EXECUTING RESEARCH...
          </span>
        ) : (
          '▶ EXECUTE RESEARCH'
        )}
      </button>

      {/* Compliance Notice */}
      <div className="bg-eagle-orange/5 border border-eagle-orange/20 rounded p-4 text-xs space-y-2">
        <div className="font-semibold text-eagle-orange">⚠ COMPLIANCE NOTICE</div>
        <div className="text-gray-400">
          All research requests are validated against strict legal and ethical boundaries. Unauthorized activities are automatically blocked.
        </div>
      </div>
    </div>
  )
}
