import React, { useState } from 'react'
import { useResearchStore } from '../lib/store'
import { eagleEyeAPI } from '../lib/api'

export default function ReportGenerator() {
  const store = useResearchStore()
  const [selectedFormat, setSelectedFormat] = useState<'json' | 'csv' | 'txt'>('json')
  const [isGenerating, setIsGenerating] = useState(false)

  if (!store.activeWorkflow) {
    return (
      <div className="p-6 text-center text-gray-400">
        <div>No active workflow to report on</div>
        <div className="text-sm mt-2">Execute a research workflow first</div>
      </div>
    )
  }

  const handleGenerateReport = async () => {
    setIsGenerating(true)
    try {
      const request = {
        query: store.currentQuery,
        authorization: {
          purpose: store.authContext.purpose || 'professional_background',
          requestor_id: store.authContext.requestor_id || 'analyst_001',
          requestor_organization: store.authContext.requestor_organization || 'Eagle Eye',
          authorized_target: store.currentQuery,
          justification: store.authContext.justification || 'Research report generation',
          documented_lawful_basis: store.authContext.documented_lawful_basis || 'Authorized research',
        },
      }

      const response = await eagleEyeAPI.executeProfessionalResearch(request)

      if (response) {
        downloadReport(response, selectedFormat)
      }
    } catch (error) {
      console.error('Report generation failed:', error)
      alert('Report generation failed. Check console for details.')
    } finally {
      setIsGenerating(false)
    }
  }

  const downloadReport = (data: any, format: string) => {
    let content = ''
    let filename = `eagle-eye-report-${new Date().toISOString().split('T')[0]}`
    let mimeType = 'text/plain'

    if (format === 'json') {
      content = JSON.stringify(data, null, 2)
      filename += '.json'
      mimeType = 'application/json'
    } else if (format === 'csv') {
      content = generateCSV(data)
      filename += '.csv'
      mimeType = 'text/csv'
    } else {
      content = generateTextReport(data)
      filename += '.txt'
    }

    const blob = new Blob([content], { type: mimeType })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = filename
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    window.URL.revokeObjectURL(url)
  }

  const generateCSV = (data: any) => {
    const lines = []
    lines.push('Eagle Eye AI - Intelligence Report')
    lines.push(`Generated,${new Date().toISOString()}`)
    lines.push('')
    lines.push('WORKFLOW SUMMARY')
    lines.push(`Workflow ID,${data.workflow_id}`)
    lines.push(`Status,${data.status}`)
    lines.push('')
    lines.push('KEY FINDINGS')
    lines.push(`Sources Discovered,${data.summary?.total_sources_discovered || 0}`)
    lines.push(`Entities Identified,${data.summary?.entities_identified || 0}`)
    lines.push(`Relationships Found,${data.summary?.relationships_found || 0}`)
    lines.push(`Timeline Events,${data.summary?.timeline_events || 0}`)
    return lines.join('\n')
  }

  const generateTextReport = (data: any) => {
    const lines = []
    lines.push('='.repeat(80))
    lines.push('EAGLE EYE AI - INTELLIGENCE RESEARCH REPORT')
    lines.push('='.repeat(80))
    lines.push('')
    lines.push('REPORT METADATA')
    lines.push(`Generated: ${new Date().toLocaleString()}`)
    lines.push(`Workflow ID: ${data.workflow_id}`)
    lines.push(`Status: ${data.status}`)
    lines.push('')
    lines.push('RESEARCH SUMMARY')
    lines.push(`Total Sources: ${data.summary?.total_sources_discovered || 0}`)
    lines.push(`Entities Found: ${data.summary?.entities_identified || 0}`)
    lines.push(`Relationships: ${data.summary?.relationships_found || 0}`)
    lines.push(`Timeline Events: ${data.summary?.timeline_events || 0}`)
    lines.push('')
    lines.push('='.repeat(80))
    return lines.join('\n')
  }

  return (
    <div className="p-6 space-y-6">
      <div className="text-sm font-semibold text-eagle-cyan">▌ REPORT GENERATOR</div>

      {/* Format Selection */}
      <div className="space-y-3">
        <label className="text-xs font-semibold text-gray-400">Output Format</label>
        <div className="space-y-2">
          {[
            { id: 'json', label: 'JSON', desc: 'Complete data structure' },
            { id: 'csv', label: 'CSV', desc: 'Spreadsheet compatible' },
            { id: 'txt', label: 'Text', desc: 'Human readable' },
          ].map((fmt) => (
            <label key={fmt.id} className="flex items-center gap-3 p-3 cursor-pointer hover:bg-eagle-blue/10 rounded">
              <input
                type="radio"
                name="format"
                value={fmt.id}
                checked={selectedFormat === fmt.id}
                onChange={(e) => setSelectedFormat(e.target.value as any)}
              />
              <div>
                <div className="text-sm font-medium">{fmt.label}</div>
                <div className="text-xs text-gray-500">{fmt.desc}</div>
              </div>
            </label>
          ))}
        </div>
      </div>

      {/* Report Preview */}
      <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4">
        <div className="text-xs font-semibold text-eagle-cyan mb-3">Report Contents</div>
        <div className="text-xs text-gray-400 space-y-1">
          <div>✓ Workflow metadata</div>
          <div>✓ Research summary</div>
          <div>✓ Discovery results</div>
          <div>✓ Professional analysis</div>
          <div>✓ Timeline analysis</div>
          <div>✓ Relationship mapping</div>
          <div>✓ Compliance details</div>
        </div>
      </div>

      {/* File Info */}
      <div className="bg-eagle-green/5 border border-eagle-green/20 rounded p-3 text-xs text-gray-400">
        <div className="mb-2 text-eagle-green font-semibold">Export Details</div>
        <div>Format: {selectedFormat.toUpperCase()}</div>
        <div>Query: {store.currentQuery}</div>
        <div>Generated: {new Date().toLocaleString()}</div>
      </div>

      {/* Generate Button */}
      <button
        onClick={handleGenerateReport}
        disabled={isGenerating || !store.activeWorkflow}
        className="w-full px-4 py-3 bg-eagle-green/20 hover:bg-eagle-green/40 border border-eagle-green/40 text-eagle-green rounded transition disabled:opacity-50"
      >
        {isGenerating ? (
          <span className="flex items-center justify-center gap-2">
            <div className="loading-spinner" />
            GENERATING...
          </span>
        ) : (
          '📥 DOWNLOAD REPORT'
        )}
      </button>

      {/* Additional Options */}
      <div className="space-y-2 pt-4 border-t border-eagle-blue/20">
        <button className="w-full px-3 py-2 text-xs bg-eagle-purple/20 hover:bg-eagle-purple/40 border border-eagle-purple/30 rounded transition">
          📧 Email Report
        </button>
        <button className="w-full px-3 py-2 text-xs bg-eagle-orange/20 hover:bg-eagle-orange/40 border border-eagle-orange/30 rounded transition">
          ☁️ Save to Cloud
        </button>
      </div>
    </div>
  )
}
