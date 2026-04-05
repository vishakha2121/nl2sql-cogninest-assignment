import React, { useState, useEffect } from 'react'
import { Mic, MicOff } from 'lucide-react'
import Button from '../common/Button'

const VoiceInput = ({ onTranscript }) => {
  const [isListening, setIsListening] = useState(false)
  const [recognition, setRecognition] = useState(null)

  useEffect(() => {
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
      const SpeechRecognition = window.webkitSpeechRecognition || window.SpeechRecognition
      const recognitionInstance = new SpeechRecognition()
      recognitionInstance.continuous = false
      recognitionInstance.interimResults = false
      recognitionInstance.lang = 'en-US'

      recognitionInstance.onresult = (event) => {
        const transcript = event.results[0][0].transcript
        onTranscript(transcript)
        setIsListening(false)
      }

      recognitionInstance.onerror = () => {
        setIsListening(false)
      }

      setRecognition(recognitionInstance)
    }
  }, [onTranscript])

  const toggleListening = () => {
    if (isListening) {
      recognition.stop()
      setIsListening(false)
    } else {
      recognition.start()
      setIsListening(true)
    }
  }

  if (!recognition) return null

  return (
    <Button
      type="button"
      variant={isListening ? 'danger' : 'secondary'}
      onClick={toggleListening}
      className="rounded-full p-2"
    >
      {isListening ? <MicOff size={18} /> : <Mic size={18} />}
    </Button>
  )
}

export default VoiceInput