import React from 'react'
import { TrendingUp } from 'lucide-react'

const PopularQueries = () => {
  const popularQueries = [
    { query: "How many patients?", count: 156 },
    { query: "Total revenue", count: 142 },
    { query: "Top patients by spending", count: 98 },
    { query: "Revenue by doctor", count: 87 },
    { query: "Doctor appointments", count: 76 }
  ]

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">Popular Queries</h3>
      <div className="space-y-3">
        {popularQueries.map((item, index) => (
          <div key={index} className="flex justify-between items-center">
            <div className="flex items-center space-x-2">
              <TrendingUp size={14} className="text-green-500" />
              <span className="text-gray-700 dark:text-gray-300 text-sm">{item.query}</span>
            </div>
            <span className="text-sm text-gray-500 dark:text-gray-400">{item.count} times</span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default PopularQueries