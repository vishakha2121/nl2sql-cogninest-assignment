import api from './api'

export const sendQuestion = async (question, sessionId = null) => {
  try {
    const response = await api.post('/chat', {
      question,
      session_id: sessionId
    })
    return response
  } catch (error) {
    console.error('Chat service error:', error)
    throw error
  }
}

export const getSuggestions = async () => {
  try {
    const response = await api.get('/suggestions')
    return response
  } catch (error) {
    console.error('Failed to get suggestions:', error)
    return { questions: [] }
  }
}