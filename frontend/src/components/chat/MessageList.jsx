import React from 'react'
import MessageBubble from './MessageBubble'
import TypingIndicator from './TypingIndicator'

const MessageList = ({ messages, isLoading }) => {
  const messagesEndRef = React.useRef(null)

  React.useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  if (messages.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center h-full text-center py-12">
        <div className="w-20 h-20 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full flex items-center justify-center mb-4">
          <span className="text-white text-2xl">AI</span>
        </div>
        <h3 className="text-xl font-semibold text-gray-700 dark:text-gray-300 mb-2">
          Welcome to NL2SQL Assistant
        </h3>
        <p className="text-gray-500 dark:text-gray-400 max-w-md">
          Ask questions in plain English and I'll convert them to SQL queries and show you the results.
        </p>
        <div className="mt-6 grid grid-cols-1 gap-2 text-sm text-gray-500 dark:text-gray-400">
          <p>💡 Example questions:</p>
          <p className="text-xs">• "How many patients do we have?"</p>
          <p className="text-xs">• "Show me top 5 patients by total spending"</p>
          <p className="text-xs">• "What is the total revenue?"</p>
        </div>
      </div>
    )
  }

  return (
    <div className="flex-1 overflow-y-auto space-y-4">
      {messages.map((message, index) => (
        <MessageBubble key={index} message={message} />
      ))}
      {isLoading && <TypingIndicator />}
      <div ref={messagesEndRef} />
    </div>
  )
}

export default MessageList