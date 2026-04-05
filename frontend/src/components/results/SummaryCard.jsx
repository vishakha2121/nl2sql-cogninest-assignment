import React from 'react'
import { Database, CheckCircle } from 'lucide-react'

const SummaryCard = ({ message, rowCount }) => {
  return (
    <div className="bg-green-50 dark:bg-green-900/20 border border-green-200 dark:border-green-800 rounded-lg p-4">
      <div className="flex items-start space-x-3">
        <div className="flex-shrink-0">
          <CheckCircle className="text-green-500" size={20} />
        </div>
        <div className="flex-1">
          <p className="text-green-800 dark:text-green-200 font-medium">{message}</p>
          {rowCount !== undefined && (
            <div className="flex items-center mt-2 text-sm text-green-700 dark:text-green-300">
              <Database size={14} className="mr-1" />
              <span>{rowCount} row{rowCount !== 1 ? 's' : ''} returned</span>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default SummaryCard