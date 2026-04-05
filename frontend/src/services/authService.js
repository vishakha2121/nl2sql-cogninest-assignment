import api from './api'

// User login
export const login = async (email, password) => {
  try {
    const response = await api.post('/auth/login', {
      email,
      password
    })
    
    if (response.token) {
      localStorage.setItem('token', response.token)
      localStorage.setItem('user', JSON.stringify(response.user))
    }
    
    return response
  } catch (error) {
    console.error('Login failed:', error)
    throw error
  }
}

// User registration
export const register = async (userData) => {
  try {
    const response = await api.post('/auth/register', userData)
    return response
  } catch (error) {
    console.error('Registration failed:', error)
    throw error
  }
}

// User logout
export const logout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('user')
  window.location.href = '/'
}

// Get current user
export const getCurrentUser = () => {
  const userStr = localStorage.getItem('user')
  if (userStr) {
    try {
      return JSON.parse(userStr)
    } catch {
      return null
    }
  }
  return null
}

// Check if user is authenticated
export const isAuthenticated = () => {
  const token = localStorage.getItem('token')
  return !!token
}

// Get auth token
export const getToken = () => {
  return localStorage.getItem('token')
}

// Update user profile
export const updateProfile = async (userData) => {
  try {
    const response = await api.put('/auth/profile', userData)
    if (response.user) {
      localStorage.setItem('user', JSON.stringify(response.user))
    }
    return response
  } catch (error) {
    console.error('Profile update failed:', error)
    throw error
  }
}

// Change password
export const changePassword = async (oldPassword, newPassword) => {
  try {
    const response = await api.post('/auth/change-password', {
      old_password: oldPassword,
      new_password: newPassword
    })
    return response
  } catch (error) {
    console.error('Password change failed:', error)
    throw error
  }
}

// Forgot password request
export const forgotPassword = async (email) => {
  try {
    const response = await api.post('/auth/forgot-password', { email })
    return response
  } catch (error) {
    console.error('Forgot password request failed:', error)
    throw error
  }
}

// Reset password with token
export const resetPassword = async (token, newPassword) => {
  try {
    const response = await api.post('/auth/reset-password', {
      token,
      new_password: newPassword
    })
    return response
  } catch (error) {
    console.error('Password reset failed:', error)
    throw error
  }
}

// Verify email
export const verifyEmail = async (token) => {
  try {
    const response = await api.post('/auth/verify-email', { token })
    return response
  } catch (error) {
    console.error('Email verification failed:', error)
    throw error
  }
}

// Resend verification email
export const resendVerification = async (email) => {
  try {
    const response = await api.post('/auth/resend-verification', { email })
    return response
  } catch (error) {
    console.error('Resend verification failed:', error)
    throw error
  }
}

// Refresh token
export const refreshToken = async () => {
  try {
    const response = await api.post('/auth/refresh-token')
    if (response.token) {
      localStorage.setItem('token', response.token)
    }
    return response
  } catch (error) {
    console.error('Token refresh failed:', error)
    throw error
  }
}

// Setup axios interceptor for token refresh
export const setupAuthInterceptor = () => {
  api.interceptors.response.use(
    (response) => response,
    async (error) => {
      const originalRequest = error.config
      
      if (error.response?.status === 401 && !originalRequest._retry) {
        originalRequest._retry = true
        
        try {
          await refreshToken()
          return api(originalRequest)
        } catch (refreshError) {
          logout()
          return Promise.reject(refreshError)
        }
      }
      
      return Promise.reject(error)
    }
  )
}