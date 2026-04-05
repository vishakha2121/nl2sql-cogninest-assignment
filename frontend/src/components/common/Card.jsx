import React from 'react'

const Card = ({ children, title, className = '', padding = true }) => {
  return (
    <div className={`bg-white dark:bg-gray-800 rounded-xl shadow-lg ${padding ? 'p-6' : ''} ${className}`}>
      {title && (
        <div className="mb-4 pb-3 border-b border-gray-200 dark:border-gray-700">
          <h3 className="text-lg font-semibold text-gray-900 dark:text-white">{title}</h3>
        </div>
      )}
      {children}
    </div>
  )
}

export default Card