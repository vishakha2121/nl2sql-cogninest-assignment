export const isValidEmail = (email) => {
  const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  return re.test(email)
}

export const isValidPhone = (phone) => {
  const re = /^[0-9]{10}$/
  return re.test(phone)
}

export const isValidQuestion = (question) => {
  if (!question || typeof question !== 'string') return false
  if (question.trim().length === 0) return false
  if (question.length > 500) return false
  return true
}

export const isValidSQL = (sql) => {
  if (!sql) return false
  const upperSQL = sql.trim().toUpperCase()
  if (!upperSQL.startsWith('SELECT')) return false
  const dangerousKeywords = ['INSERT', 'UPDATE', 'DELETE', 'DROP', 'ALTER', 'CREATE', 'EXEC']
  return !dangerousKeywords.some(keyword => upperSQL.includes(keyword))
}

export const sanitizeInput = (input) => {
  if (!input) return ''
  return input
    .replace(/[<>]/g, '')
    .trim()
}