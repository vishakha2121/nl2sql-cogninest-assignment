import api from './api'

export const getStats = async () => {
  try {
    const response = await api.get('/stats')
    return response
  } catch (error) {
    console.error('Failed to get stats:', error)
    return {
      total_patients: 0,
      total_doctors: 0,
      total_appointments: 0,
      total_revenue: 0
    }
  }
}

export const getHealth = async () => {
  try {
    const response = await api.get('/health')
    return response
  } catch (error) {
    console.error('Health check failed:', error)
    return { status: 'error', database: 'disconnected' }
  }
}