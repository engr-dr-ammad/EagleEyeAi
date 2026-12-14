import React, { useState, useEffect } from 'react'
import { useResearchStore } from '../lib/store'

interface Window {
  webkitSpeechRecognition?: any
  SpeechRecognition?: any
}

export default function VoiceCommand() {
  const store = useResearchStore()
  const [isListening, setIsListening] = useState(false)
  const [transcript, setTranscript] = useState('')
  const [isSpeaking, setIsSpeaking] = useState(false)
  const [recognition, setRecognition] = useState<any>(null)

  useEffect(() => {
    // Initialize speech recognition
    const SpeechRecognition = (window as Window).SpeechRecognition || (window as Window).webkitSpeechRecognition
    if (SpeechRecognition) {
      const recognizer = new SpeechRecognition()
      recognizer.continuous = false
      recognizer.interimResults = true
      recognizer.lang = 'en-US'

      recognizer.onstart = () => {
        setIsListening(true)
      }

      recognizer.onresult = (event: any) => {
        let interimTranscript = ''
        for (let i = event.resultIndex; i < event.results.length; i++) {
          const transcript = event.results[i][0].transcript
          if (event.results[i].isFinal) {
            processVoiceCommand(transcript)
          } else {
            interimTranscript += transcript
          }
        }
        setTranscript(interimTranscript)
      }

      recognizer.onerror = (event: any) => {
        console.error('Speech recognition error:', event.error)
      }

      recognizer.onend = () => {
        setIsListening(false)
      }

      setRecognition(recognizer)
    }
  }, [])

  const processVoiceCommand = (command: string) => {
    const lowerCommand = command.toLowerCase()
    setTranscript('')

    // Parse voice commands
    if (lowerCommand.includes('search') || lowerCommand.includes('research')) {
      const query = command.replace(/search|research/gi, '').trim()
      if (query) {
        store.setCurrentQuery(query)
        speak(`Searching for ${query}`)
      }
    } else if (lowerCommand.includes('professional')) {
      speak('Professional research workflow selected')
    } else if (lowerCommand.includes('business')) {
      speak('Business intelligence workflow selected')
    } else if (lowerCommand.includes('execute') || lowerCommand.includes('start')) {
      speak('Executing research')
      // Trigger research execution
    } else if (lowerCommand.includes('clear')) {
      store.clearHistory()
      speak('History cleared')
    } else if (lowerCommand.includes('status')) {
      const status = store.activeWorkflow?.status || 'No active workflow'
      speak(`Current status: ${status}`)
    }
  }

  const speak = (text: string) => {
    const utterance = new SpeechSynthesisUtterance(text)
    utterance.rate = 0.9
    utterance.onstart = () => setIsSpeaking(true)
    utterance.onend = () => setIsSpeaking(false)
    window.speechSynthesis.speak(utterance)
  }

  const toggleListening = () => {
    if (isListening) {
      recognition?.stop()
    } else {
      recognition?.start()
    }
  }

  return (
    <div className="fixed bottom-6 right-6 space-y-3">
      {/* Voice Command Button */}
      <button
        onClick={toggleListening}
        className={`w-16 h-16 rounded-full flex items-center justify-center transition transform ${
          isListening
            ? 'bg-eagle-red/30 border-2 border-eagle-red scale-110 animate-pulse'
            : 'bg-eagle-purple/20 border-2 border-eagle-purple hover:bg-eagle-purple/40'
        }`}
        title={isListening ? 'Listening...' : 'Click to speak'}
      >
        <div className="text-2xl">{isListening ? '🎙️' : '🎤'}</div>
      </button>

      {/* Transcript Display */}
      {transcript && (
        <div className="bg-eagle-blue/10 border border-eagle-blue/20 rounded p-3 w-64 text-sm">
          <div className="text-xs text-gray-400 mb-1">Listening:</div>
          <div className="text-eagle-cyan italic">{transcript}</div>
        </div>
      )}

      {/* Voice Response */}
      {isSpeaking && (
        <div className="bg-eagle-green/10 border border-eagle-green/20 rounded p-3 w-64 text-sm">
          <div className="text-xs text-gray-400 mb-1">Response:</div>
          <div className="text-eagle-green animate-pulse">Speaking...</div>
        </div>
      )}

      {/* Voice Commands Help */}
      <button
        className="text-xs text-gray-400 hover:text-eagle-cyan transition underline"
        onClick={() => speak('Available commands: search, research, professional, business, execute, start, clear, status')}
      >
        📖 Voice Commands
      </button>
    </div>
  )
}
