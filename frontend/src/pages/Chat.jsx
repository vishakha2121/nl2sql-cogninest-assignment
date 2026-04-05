import React from 'react'
import ChatInterface from '../components/chat/ChatInterface'

const Chat = () => {
  return (
    <div className="space-y-4">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Chat with your Database</h1>
        <p className="text-gray-600 dark:text-gray-400 mt-1">Ask questions in plain English and get SQL results instantly</p>
      </div>
      
      <ChatInterface />
    </div>
  )
}

export default Chat