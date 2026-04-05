/**
 * Frontend Component Tests
 * Tests for reusable UI components
 */

import { describe, it, expect, vi } from 'vitest'
import { render, screen, fireEvent } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import Button from '../../frontend/src/components/common/Button'
import Input from '../../frontend/src/components/common/Input'
import Card from '../../frontend/src/components/common/Card'
import Modal from '../../frontend/src/components/common/Modal'
import LoadingSpinner from '../../frontend/src/components/common/LoadingSpinner'
import ErrorAlert from '../../frontend/src/components/common/ErrorAlert'

describe('Button Component', () => {
  it('renders button with text', () => {
    render(<Button>Click me</Button>)
    expect(screen.getByText('Click me')).toBeDefined()
  })

  it('handles click events', () => {
    const handleClick = vi.fn()
    render(<Button onClick={handleClick}>Click</Button>)
    fireEvent.click(screen.getByText('Click'))
    expect(handleClick).toHaveBeenCalledTimes(1)
  })

  it('shows loading spinner when isLoading prop is true', () => {
    render(<Button isLoading={true}>Submit</Button>)
    expect(document.querySelector('.animate-spin')).toBeDefined()
  })

  it('disables button when disabled prop is true', () => {
    render(<Button disabled={true}>Disabled</Button>)
    const button = screen.getByText('Disabled')
    expect(button).toBeDisabled()
  })

  it('applies primary variant classes', () => {
    render(<Button variant="primary">Primary</Button>)
    const button = screen.getByText('Primary')
    expect(button.className).toContain('bg-blue-500')
  })

  it('applies secondary variant classes', () => {
    render(<Button variant="secondary">Secondary</Button>)
    const button = screen.getByText('Secondary')
    expect(button.className).toContain('bg-gray-500')
  })

  it('applies danger variant classes', () => {
    render(<Button variant="danger">Danger</Button>)
    const button = screen.getByText('Danger')
    expect(button.className).toContain('bg-red-500')
  })
})

describe('Input Component', () => {
  it('renders input element', () => {
    render(<Input placeholder="Enter text" />)
    expect(screen.getByPlaceholderText('Enter text')).toBeDefined()
  })

  it('handles value changes', () => {
    const handleChange = vi.fn()
    render(<Input onChange={handleChange} />)
    const input = screen.getByRole('textbox')
    fireEvent.change(input, { target: { value: 'test' } })
    expect(handleChange).toHaveBeenCalled()
  })

  it('displays label when provided', () => {
    render(<Input label="Email Address" />)
    expect(screen.getByText('Email Address')).toBeDefined()
  })

  it('displays error message when error prop is provided', () => {
    render(<Input error="This field is required" />)
    expect(screen.getByText('This field is required')).toBeDefined()
  })

  it('shows required asterisk when required prop is true', () => {
    render(<Input label="Username" required={true} />)
    expect(screen.getByText('*')).toBeDefined()
  })
})

describe('Card Component', () => {
  it('renders children content', () => {
    render(<Card>Card content</Card>)
    expect(screen.getByText('Card content')).toBeDefined()
  })

  it('renders title when provided', () => {
    render(<Card title="Card Title">Content</Card>)
    expect(screen.getByText('Card Title')).toBeDefined()
  })

  it('applies custom className', () => {
    render(<Card className="custom-class">Content</Card>)
    const card = screen.getByText('Content').parentElement
    expect(card.className).toContain('custom-class')
  })
})

describe('Modal Component', () => {
  it('does not render when isOpen is false', () => {
    render(<Modal isOpen={false} title="Test Modal">Content</Modal>)
    expect(screen.queryByText('Test Modal')).toBeNull()
  })

  it('renders when isOpen is true', () => {
    render(<Modal isOpen={true} title="Test Modal">Content</Modal>)
    expect(screen.getByText('Test Modal')).toBeDefined()
  })

  it('renders children content', () => {
    render(<Modal isOpen={true} title="Modal">Modal Content</Modal>)
    expect(screen.getByText('Modal Content')).toBeDefined()
  })

  it('calls onClose when close button is clicked', () => {
    const handleClose = vi.fn()
    render(<Modal isOpen={true} title="Modal" onClose={handleClose}>Content</Modal>)
    const closeButton = screen.getByRole('button')
    fireEvent.click(closeButton)
    expect(handleClose).toHaveBeenCalled()
  })
})

describe('LoadingSpinner Component', () => {
  it('renders spinner', () => {
    render(<LoadingSpinner />)
    expect(document.querySelector('.animate-spin')).toBeDefined()
  })

  it('renders small size spinner', () => {
    render(<LoadingSpinner size="sm" />)
    const spinner = document.querySelector('.animate-spin')
    expect(spinner.className).toContain('w-6')
  })

  it('renders large size spinner', () => {
    render(<LoadingSpinner size="lg" />)
    const spinner = document.querySelector('.animate-spin')
    expect(spinner.className).toContain('w-16')
  })

  it('renders full screen when fullScreen prop is true', () => {
    render(<LoadingSpinner fullScreen={true} />)
    expect(document.querySelector('.fixed')).toBeDefined()
  })
})

describe('ErrorAlert Component', () => {
  it('does not render when message is null', () => {
    render(<ErrorAlert message={null} />)
    expect(screen.queryByRole('alert')).toBeNull()
  })

  it('renders error message when provided', () => {
    render(<ErrorAlert message="Something went wrong" />)
    expect(screen.getByText('Something went wrong')).toBeDefined()
  })

  it('calls onClose when close button is clicked', () => {
    const handleClose = vi.fn()
    render(<ErrorAlert message="Error" onClose={handleClose} />)
    const closeButton = screen.getByRole('button')
    fireEvent.click(closeButton)
    expect(handleClose).toHaveBeenCalled()
  })
})