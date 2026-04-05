import React, { useState } from 'react'
import { Send, Trash2 } from 'lucide-react'
import Button from '../common/Button'

const InputBox = ({ onSend, isLoading, onClear }) => {
  const [input, setInput] = useState('')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (input.trim() && !isLoading) {
      onSend(input.trim())
      setInput('')
    }
  }

  return (
    <form onSubmit={handleSubmit} className="mt-4 flex space-x-2">
      <div className="flex-1 relative">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question in plain English..."
          className="w-full px-4 py-3 pr-12 border border-gray-300 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-800 dark:text-white transition-all"
          disabled={isLoading}
        />
      </div>
      <Button type="submit" variant="primary" isLoading={isLoading} disabled={!input.trim()}>
        <Send size={18} />
      </Button>
      <Button type="button" variant="secondary" onClick={onClear}>
        <Trash2 size={18} />
      </Button>
    </form>
  )
}

export default InputBox