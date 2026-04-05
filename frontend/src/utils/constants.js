export const API_ENDPOINTS = {
  CHAT: '/chat',
  HEALTH: '/health',
  HISTORY: '/history',
  STATS: '/stats',
  SUGGESTIONS: '/suggestions',
}

export const HTTP_STATUS = {
  OK: 200,
  CREATED: 201,
  BAD_REQUEST: 400,
  UNAUTHORIZED: 401,
  FORBIDDEN: 403,
  NOT_FOUND: 404,
  INTERNAL_SERVER_ERROR: 500,
}

export const CHART_TYPES = ['bar', 'line', 'pie', 'scatter', 'area']

export const APPOINTMENT_STATUSES = ['Scheduled', 'Completed', 'Cancelled', 'No-Show']

export const INVOICE_STATUSES = ['Paid', 'Pending', 'Overdue']

export const GENDERS = ['M', 'F']

export const SPECIALIZATIONS = [
  'Cardiology',
  'Dermatology',
  'Orthopedics',
  'General Medicine',
  'Pediatrics',
]

export const DEFAULT_SETTINGS = {
  theme: 'light',
  autoExecute: true,
  maxResults: 100,
  apiUrl: 'http://localhost:8000',
}