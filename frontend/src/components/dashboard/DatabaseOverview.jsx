import React, { useEffect, useState } from 'react'
import { Database, Table } from 'lucide-react'

const DatabaseOverview = () => {
  const [tables, setTables] = useState([
    { name: 'patients', count: 200 },
    { name: 'doctors', count: 15 },
    { name: 'appointments', count: 500 },
    { name: 'treatments', count: 350 },
    { name: 'invoices', count: 300 }
  ])

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
      <div className="flex items-center space-x-2 mb-4">
        <Database className="text-blue-500" size={20} />
        <h3 className="text-lg font-semibold text-gray-900 dark:text-white">Database Overview</h3>
      </div>
      <div className="space-y-2">
        {tables.map((table, index) => (
          <div key={index} className="flex justify-between items-center py-2 border-b border-gray-100 dark:border-gray-700">
            <div className="flex items-center space-x-2">
              <Table size={14} className="text-gray-400" />
              <span className="text-gray-700 dark:text-gray-300">{table.name}</span>
            </div>
            <span className="text-sm text-gray-500 dark:text-gray-400">{table.count.toLocaleString()} records</span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default DatabaseOverview