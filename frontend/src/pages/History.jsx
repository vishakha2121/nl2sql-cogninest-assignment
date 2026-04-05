import React, { useEffect, useState } from 'react'
import { Clock, Database, ChevronRight } from 'lucide-react'
import { getHistory } from '../services/historyService'
import { formatDistanceToNow } from 'date-fns'

const History = () => {
  const [queries, setQueries] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchHistory()
  }, [])

  const fetchHistory = async () => {
    try {
      const data = await getHistory()
      setQueries(data.queries || [])
    } catch (error) {
      console.error('Failed to fetch history:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Query History</h1>
        <p className="text-gray-600 dark:text-gray-400 mt-1">View all your past queries and results</p>
      </div>

      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-lg overflow-hidden">
        {queries.length === 0 ? (
          <div className="text-center py-12">
            <Database className="mx-auto text-gray-400 mb-4" size={48} />
            <p className="text-gray-500 dark:text-gray-400">No queries yet. Start chatting to see history!</p>
          </div>
        ) : (
          <div className="divide-y divide-gray-200 dark:divide-gray-700">
            {queries.map((query, index) => (
              <div key={index} className="p-6 hover:bg-gray-50 dark:hover:bg-gray-700 transition cursor-pointer">
                <div className="flex justify-between items-start">
                  <div className="flex-1">
                    <p className="text-gray-900 dark:text-white font-medium text-lg">{query.question}</p>
                    <div className="flex items-center mt-2 space-x-4 text-sm text-gray-500 dark:text-gray-400">
                      <div className="flex items-center">
                        <Clock size={14} className="mr-1" />
                        <span>{formatDistanceToNow(new Date(query.timestamp), { addSuffix: true })}</span>
                      </div>
                      <div className="flex items-center">
                        <Database size={14} className="mr-1" />
                        <span>{query.row_count || 0} results</span>
                      </div>
                    </div>
                    {query.sql && (
                      <pre className="mt-3 p-3 bg-gray-100 dark:bg-gray-900 rounded-lg text-xs overflow-x-auto">
                        <code>{query.sql}</code>
                      </pre>
                    )}
                  </div>
                  <ChevronRight size={20} className="text-gray-400" />
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default History