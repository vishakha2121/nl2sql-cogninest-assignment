import api from './api'

export const getHistory = async (limit = 50, offset = 0) => {
  try {
    const response = await api.get(`/history?limit=${limit}&offset=${offset}`)
    return response
  } catch (error) {
    console.error('Failed to get history:', error)
    return { queries: [], total: 0 }
  }
}

export const saveToHistory = async (question, sql, success) => {
  try {
    await api.post('/history/save', { question, sql, success })
  } catch (error) {
    console.error('Failed to save to history:', error)
  }
}