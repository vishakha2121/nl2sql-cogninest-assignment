import React, { useState, useRef, useEffect } from 'react'
import ChatContainer from './ChatContainer'
import InputBox from './InputBox'
import SuggestionChips from './SuggestionChips'
import { useChat } from '../../hooks/useChat'

const ChatInterface = () => {
  const { messages, isLoading, sendMessage, clearChat } = useChat()
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const suggestions = [
    "How many patients do we have?",
    "Show me top 5 patients by spending",
    "What is total revenue?",
    "Show revenue by doctor",
    "Which doctor has most appointments?"
  ]

  return (
    <div className="flex flex-col h-[calc(100vh-12rem)]">
      <ChatContainer messages={messages} isLoading={isLoading} />
      <div ref={messagesEndRef} />
      <SuggestionChips suggestions={suggestions} onSelect={sendMessage} />
      <InputBox onSend={sendMessage} isLoading={isLoading} onClear={clearChat} />
    </div>
  )
}

export default ChatInterface