import React, { createContext, useContext, useState, useEffect } from 'react'
import { useLocalStorage } from '../hooks/useLocalStorage'

const AppContext = createContext()

export const useApp = () => {
  const context = useContext(AppContext)
  if (!context) {
    throw new Error('useApp must be used within AppProvider')
  }
  return context
}

export const AppProvider = ({ children }) => {
  const [sessionId, setSessionId] = useState(null)
  const [maxResults, setMaxResults] = useLocalStorage('maxResults', 100)
  const [autoExecute, setAutoExecute] = useLocalStorage('autoExecute', true)

  useEffect(() => {
    // Generate session ID on mount
    if (!sessionId) {
      setSessionId(crypto.randomUUID?.() || Math.random().toString(36).substring(2))
    }
  }, [sessionId])

  const value = {
    sessionId,
    maxResults,
    setMaxResults,
    autoExecute,
    setAutoExecute,
  }

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>
}