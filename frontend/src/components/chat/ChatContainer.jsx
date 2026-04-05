import React from 'react'
import MessageBubble from './MessageBubble'
import TypingIndicator from './TypingIndicator'

const ChatContainer = ({ messages, isLoading }) => {
  return (
    <div className="flex-1 overflow-y-auto bg-gray-50 dark:bg-gray-900 rounded-xl p-4 space-y-4">
      {messages.length === 0 ? (
        <div className="flex flex-col items-center justify-center h-full text-center">
          <div className="w-20 h-20 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full flex items-center justify-center mb-4">
            <span className="text-white text-2xl">AI</span>
          </div>
          <h3 className="text-xl font-semibold text-gray-700 dark:text-gray-300 mb-2">
            Welcome to NL2SQL Assistant
          </h3>
          <p className="text-gray-500 dark:text-gray-400 max-w-md">
            Ask questions in plain English and I'll convert them to SQL queries and show you the results.
          </p>
        </div>
      ) : (
        messages.map((message, index) => (
          <MessageBubble key={index} message={message} />
        ))
      )}
      {isLoading && <TypingIndicator />}
    </div>
  )
}

export default ChatContainer