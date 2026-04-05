import React, { useEffect, useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

const ActivityChart = () => {
  const [data, setData] = useState([])

  useEffect(() => {
    // Simulate data - in production, fetch from API
    const mockData = [
      { month: 'Jan', queries: 45 },
      { month: 'Feb', queries: 52 },
      { month: 'Mar', queries: 61 },
      { month: 'Apr', queries: 58 },
      { month: 'May', queries: 67 },
      { month: 'Jun', queries: 73 }
    ]
    setData(mockData)
  }, [])

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">Query Activity</h3>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="month" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="queries" fill="#3b82f6" radius={[4, 4, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}

export default ActivityChart