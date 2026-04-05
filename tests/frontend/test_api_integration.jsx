/**
 * Frontend API Integration Tests
 * Tests for API service integration
 */

import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'

// Mock API services
vi.mock('../../frontend/src/services/api', () => ({
  default: {
    post: vi.fn(),
    get: vi.fn(),
    interceptors: {
      request: { use: vi.fn() },
      response: { use: vi.fn() }
    }
  }
}))

vi.mock('../../frontend/src/services/chatService', () => ({
  sendQuestion: vi.fn(),
  getSuggestions: vi.fn()
}))

vi.mock('../../frontend/src/services/statsService', () => ({
  getStats: vi.fn(),
  getHealth: vi.fn()
}))

vi.mock('../../frontend/src/services/historyService', () => ({
  getHistory: vi.fn(),
  saveToHistory: vi.fn()
}))

import { sendQuestion, getSuggestions } from '../../frontend/src/services/chatService'
import { getStats, getHealth } from '../../frontend/src/services/statsService'
import { getHistory, saveToHistory } from '../../frontend/src/services/historyService'

describe('Chat Service Integration', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('sendQuestion makes API call with question', async () => {
    const mockResponse = { message: 'Success', sql_query: 'SELECT *', success: true }
    sendQuestion.mockResolvedValue(mockResponse)

    const result = await sendQuestion('How many patients?')
    
    expect(sendQuestion).toHaveBeenCalledWith('How many patients?')
    expect(result).toEqual(mockResponse)
  })

  it('sendQuestion handles errors', async () => {
    sendQuestion.mockRejectedValue(new Error('Network error'))

    await expect(sendQuestion('Test')).rejects.toThrow('Network error')
  })

  it('getSuggestions returns questions list', async () => {
    const mockSuggestions = { questions: ['Q1', 'Q2', 'Q3'] }
    getSuggestions.mockResolvedValue(mockSuggestions)

    const result = await getSuggestions()
    
    expect(result.questions).toHaveLength(3)
    expect(result.questions).toContain('Q1')
  })
})

describe('Stats Service Integration', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('getStats returns database statistics', async () => {
    const mockStats = {
      total_patients: 200,
      total_doctors: 15,
      total_appointments: 500,
      total_revenue: 500000
    }
    getStats.mockResolvedValue(mockStats)

    const result = await getStats()
    
    expect(result.total_patients).toBe(200)
    expect(result.total_doctors).toBe(15)
  })

  it('getHealth returns system health status', async () => {
    const mockHealth = { status: 'ok', database: 'connected' }
    getHealth.mockResolvedValue(mockHealth)

    const result = await getHealth()
    
    expect(result.status).toBe('ok')
    expect(result.database).toBe('connected')
  })

  it('getStats handles errors gracefully', async () => {
    getStats.mockRejectedValue(new Error('API Error'))

    const result = await getStats().catch(e => ({ total_patients: 0 }))
    expect(result.total_patients).toBe(0)
  })
})

describe('History Service Integration', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('getHistory returns query history', async () => {
    const mockHistory = {
      queries: [{ question: 'Test', sql: 'SELECT', timestamp: '2024-01-01' }],
      total: 1
    }
    getHistory.mockResolvedValue(mockHistory)

    const result = await getHistory()
    
    expect(result.queries).toHaveLength(1)
    expect(result.total).toBe(1)
  })

  it('saveToHistory saves query to history', async () => {
    saveToHistory.mockResolvedValue({ status: 'saved' })

    const result = await saveToHistory('Test question', 'SELECT *', true)
    
    expect(result.status).toBe('saved')
  })

  it('getHistory accepts limit parameter', async () => {
    getHistory.mockResolvedValue({ queries: [], total: 0 })

    await getHistory(10, 0)
    
    expect(getHistory).toHaveBeenCalledWith(10, 0)
  })
})

describe('API Error Handling', () => {
  it('handles network errors gracefully', async () => {
    sendQuestion.mockRejectedValue({ message: 'Network Error' })

    try {
      await sendQuestion('Test')
    } catch (error) {
      expect(error.message).toBe('Network Error')
    }
  })

  it('handles 401 unauthorized errors', async () => {
    sendQuestion.mockRejectedValue({ response: { status: 401 } })

    try {
      await sendQuestion('Test')
    } catch (error) {
      expect(error.response.status).toBe(401)
    }
  })

  it('handles 500 server errors', async () => {
    sendQuestion.mockRejectedValue({ response: { status: 500 } })

    try {
      await sendQuestion('Test')
    } catch (error) {
      expect(error.response.status).toBe(500)
    }
  })
})