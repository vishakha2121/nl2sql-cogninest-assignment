import React, { useEffect } from 'react'
import { CheckCircle, XCircle, Info, AlertTriangle, X } from 'lucide-react'

const Toast = ({ type, message, onClose, duration = 3000 }) => {
  useEffect(() => {
    const timer = setTimeout(() => {
      onClose()
    }, duration)
    return () => clearTimeout(timer)
  }, [duration, onClose])

  const icons = {
    success: <CheckCircle className="text-green-500" size={20} />,
    error: <XCircle className="text-red-500" size={20} />,
    info: <Info className="text-blue-500" size={20} />,
    warning: <AlertTriangle className="text-yellow-500" size={20} />
  }

  const bgColors = {
    success: 'bg-green-50 dark:bg-green-900/20 border-green-200',
    error: 'bg-red-50 dark:bg-red-900/20 border-red-200',
    info: 'bg-blue-50 dark:bg-blue-900/20 border-blue-200',
    warning: 'bg-yellow-50 dark:bg-yellow-900/20 border-yellow-200'
  }

  return (
    <div className={`fixed bottom-4 right-4 flex items-center space-x-3 px-4 py-3 rounded-lg shadow-lg border animate-slide-up ${bgColors[type]}`}>
      {icons[type]}
      <span className="text-gray-800 dark:text-gray-200 text-sm">{message}</span>
      <button onClick={onClose} className="text-gray-400 hover:text-gray-600">
        <X size={16} />
      </button>
    </div>
  )
}

export default Toast