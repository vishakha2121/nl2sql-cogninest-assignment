/**
 * Frontend Chat Component Tests
 * Tests for chat functionality
 */

import { describe, it, expect, vi, beforeEach } from 'vitest'
import { render, screen, fireEvent, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import Chat from '../../frontend/src/pages/Chat'
import ChatInterface from '../../frontend/src/components/chat/ChatInterface'
import MessageBubble from '../../frontend/src/components/chat/MessageBubble'
import InputBox from '../../frontend/src/components/chat/InputBox'

// Mock dependencies
vi.mock('../../frontend/src/services/chatService', () => ({
  sendQuestion: vi.fn(() => Promise.resolve({
    message: 'Test response',
    sql_query: 'SELECT * FROM patients',
    rows: [],
    row_count: 0,
    success: true
  })),
  getSuggestions: vi.fn(() => Promise.resolve({ questions: ['Test question'] }))
}))

describe('Chat Component', () => {
  it('renders chat interface', () => {
    render(<Chat />)
    expect(screen.getByText(/Chat with your Database/i)).toBeDefined()
  })

  it('displays input box', () => {
    render(<ChatInterface />)
    expect(screen.getByPlaceholderText(/Ask a question/i)).toBeDefined()
  })

  it('sends message on submit', async () => {
    const mockSend = vi.fn()
    render(<InputBox onSend={mockSend} isLoading={false} />)
    
    const input = screen.getByPlaceholderText(/Ask a question/i)
    const button = screen.getByRole('button', { name: /send/i })
    
    fireEvent.change(input, { target: { value: 'How many patients?' } })
    fireEvent.click(button)
    
    expect(mockSend).toHaveBeenCalledWith('How many patients?')
  })

  it('disables input while loading', () => {
    render(<InputBox onSend={vi.fn()} isLoading={true} />)
    const input = screen.getByPlaceholderText(/Ask a question/i)
    expect(input).toBeDisabled()
  })

  it('renders user message bubble', () => {
    const message = { role: 'user', content: 'Test user message' }
    render(<MessageBubble message={message} />)
    expect(screen.getByText('Test user message')).toBeDefined()
  })

  it('renders assistant message bubble', () => {
    const message = { role: 'assistant', content: 'Test assistant response' }
    render(<MessageBubble message={message} />)
    expect(screen.getByText('Test assistant response')).toBeDefined()
  })
})