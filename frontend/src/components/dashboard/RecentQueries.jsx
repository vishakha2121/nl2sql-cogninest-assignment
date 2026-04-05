import React, { useEffect, useState } from 'react'
import { Clock, ChevronRight } from 'lucide-react'
import { getHistory } from '../../services/historyService'
import { formatDistanceToNow } from 'date-fns'

const RecentQueries = () => {
  const [queries, setQueries] = useState([])

  useEffect(() => {
    fetchHistory()
  }, [])

  const fetchHistory = async () => {
    try {
      const data = await getHistory()
      setQueries(data.queries || [])
    } catch (error) {
      console.error('Failed to fetch history:', error)
    }
  }

  if (queries.length === 0) {
    return (
      <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
        <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">Recent Queries</h3>
        <p className="text-gray-500 dark:text-gray-400 text-center py-8">No recent queries yet</p>
      </div>
    )
  }

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-lg overflow-hidden">
      <div className="p-6 border-b border-gray-200 dark:border-gray-700">
        <h3 className="text-lg font-semibold text-gray-900 dark:text-white">Recent Queries</h3>
      </div>
      <div className="divide-y divide-gray-200 dark:divide-gray-700">
        {queries.slice(0, 5).map((query, index) => (
          <div key={index} className="p-4 hover:bg-gray-50 dark:hover:bg-gray-700 transition cursor-pointer">
            <div className="flex justify-between items-start">
              <div className="flex-1">
                <p className="text-gray-900 dark:text-white font-medium">{query.question}</p>
                <div className="flex items-center mt-1 text-sm text-gray-500 dark:text-gray-400">
                  <Clock size={12} className="mr-1" />
                  <span>{formatDistanceToNow(new Date(query.timestamp), { addSuffix: true })}</span>
                </div>
              </div>
              <ChevronRight size={20} className="text-gray-400" />
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default RecentQueries