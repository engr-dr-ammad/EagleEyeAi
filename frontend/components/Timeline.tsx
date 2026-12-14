import React from 'react'
import { useResearchStore } from '../lib/store'

export default function Timeline() {
  const store = useResearchStore()

  if (!store.activeWorkflow?.phases?.timeline) {
    return (
      <div className="h-full p-6 flex items-center justify-center text-gray-400">
        <div className="text-center">
          <div className="text-lg mb-2">No Timeline Data</div>
          <div className="text-sm">Execute professional research to generate timeline</div>
        </div>
      </div>
    )
  }

  const timelineData = store.activeWorkflow.phases.timeline.metadata
  const events = timelineData?.events || []
  const milestones = timelineData?.milestones || []

  return (
    <div className="h-full p-6 overflow-auto">
      <div className="space-y-6">
        {/* Timeline Stats */}
        <div className="grid grid-cols-3 gap-4">
          <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4">
            <div className="text-xs text-gray-400 mb-2">TOTAL EVENTS</div>
            <div className="text-2xl font-bold text-eagle-cyan">{events.length}</div>
          </div>
          <div className="bg-eagle-green/5 border border-eagle-green/20 rounded p-4">
            <div className="text-xs text-gray-400 mb-2">MILESTONES</div>
            <div className="text-2xl font-bold text-eagle-green">{milestones.length}</div>
          </div>
          <div className="bg-eagle-purple/5 border border-eagle-purple/20 rounded p-4">
            <div className="text-xs text-gray-400 mb-2">TIMESPAN</div>
            <div className="text-2xl font-bold text-eagle-purple">
              {timelineData?.timespan_years?.toFixed(1) || 0} yrs
            </div>
          </div>
        </div>

        {/* Event Distribution */}
        {timelineData?.event_distribution && (
          <div className="bg-eagle-blue/5 border border-eagle-blue/20 rounded p-4">
            <div className="text-sm font-semibold text-eagle-cyan mb-3">▌ EVENT TYPES</div>
            <div className="grid grid-cols-2 gap-2">
              {Object.entries(timelineData.event_distribution).map(([type, count]) => (
                <div key={type} className="flex justify-between text-xs">
                  <span className="text-gray-400 capitalize">{type}:</span>
                  <span className="font-semibold">{count}</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Timeline Events */}
        <div className="space-y-3">
          <div className="text-sm font-semibold text-eagle-cyan">▌ CHRONOLOGICAL EVENTS</div>
          <div className="space-y-3 relative pl-6">
            {events.slice(0, 15).map((event: any, idx: number) => {
              const isMilestone = milestones.some(m => m.date === event.date && m.title === event.title)
              return (
                <div key={idx} className={`timeline-item ${isMilestone ? 'milestone' : ''}`}>
                  <div className={`timeline-dot ${isMilestone ? 'milestone' : ''}`} />
                  <div className="pb-4">
                    <div className="flex items-center justify-between mb-1">
                      <div className={`text-sm font-semibold ${isMilestone ? 'text-eagle-green' : 'text-eagle-blue'}`}>
                        {event.title}
                      </div>
                      <div className="text-xs text-gray-400">
                        {new Date(event.date).toLocaleDateString()}
                      </div>
                    </div>
                    <div className="text-xs text-gray-400">
                      {event.description}
                    </div>
                    {event.organization && (
                      <div className="text-xs text-gray-500 mt-1">
                        📍 {event.organization}
                      </div>
                    )}
                    <div className="text-xs mt-1">
                      <span className={`px-2 py-1 rounded ${
                        event.confidence > 0.8
                          ? 'confidence-high'
                          : event.confidence > 0.5
                          ? 'confidence-medium'
                          : 'confidence-low'
                      }`}>
                        {Math.round(event.confidence * 100)}% confident
                      </span>
                    </div>
                  </div>
                </div>
              )
            })}
          </div>
        </div>

        {/* Timeline Gaps */}
        {timelineData?.gaps && timelineData.gaps.length > 0 && (
          <div className="bg-eagle-orange/5 border border-eagle-orange/20 rounded p-4">
            <div className="text-sm font-semibold text-eagle-orange mb-3">⚠ TIMELINE GAPS</div>
            <div className="space-y-2">
              {timelineData.gaps.map((gap: any, idx: number) => (
                <div key={idx} className="text-xs text-gray-400">
                  {new Date(gap.start_date).toLocaleDateString()} to{' '}
                  {new Date(gap.end_date).toLocaleDateString()} ({gap.gap_years?.toFixed(1)} years)
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
