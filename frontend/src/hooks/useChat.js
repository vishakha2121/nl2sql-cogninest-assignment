import { useState, useCallback } from 'react'
import toast from 'react-hot-toast'
import { sendQuestion } from '../services/chatService'
import { saveToHistory } from '../services/historyService'

export const useChat = () => {
  const [messages, setMessages] = useState([])
  const [isLoading, setIsLoading] = useState(false)

  const sendMessage = useCallback(async (question) => {
    if (!question.trim()) return

    // Add user message
    const userMessage = { role: 'user', content: question }
    setMessages(prev => [...prev, userMessage])
    setIsLoading(true)

    try {
      const response = await sendQuestion(question)
      
      // Format assistant response
      let assistantContent = response.message || 'No response generated.'
      
      if (response.sql_query) {
        assistantContent += `\n\n\`\`\`sql\n${response.sql_query}\n\`\`\``
      }
      
      if (response.rows && response.rows.length > 0) {
        assistantContent += `\n\n**Results:** Found ${response.row_count} row(s).`
        
        // Add table preview
        if (response.columns && response.rows.length <= 10) {
          assistantContent += '\n\n| ' + response.columns.join(' | ') + ' |'
          assistantContent += '\n|' + response.columns.map(() => '---').join('|') + '|'
          response.rows.slice(0, 5).forEach(row => {
            assistantContent += '\n| ' + row.map(cell => String(cell).slice(0, 50)).join(' | ') + ' |'
          })
          if (response.rows.length > 5) {
            assistantContent += `\n\n*... and ${response.rows.length - 5} more rows*`
          }
        }
      }
      
      const assistantMessage = { role: 'assistant', content: assistantContent }
      setMessages(prev => [...prev, assistantMessage])
      
      // Save to history
      await saveToHistory(question, response.sql_query, response.success)
      
      if (!response.success) {
        toast.error(response.error || 'Failed to process query')
      }
      
    } catch (error) {
      const errorMessage = error.message || 'An error occurred. Please try again.'
      setMessages(prev => [...prev, { role: 'assistant', content: `❌ Error: ${errorMessage}` }])
      toast.error(errorMessage)
    } finally {
      setIsLoading(false)
    }
  }, [])

  const clearChat = useCallback(() => {
    setMessages([])
    toast.success('Chat cleared')
  }, [])

  return { messages, isLoading, sendMessage, clearChat }
}