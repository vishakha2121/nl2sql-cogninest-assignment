import React from 'react'
import { Download, FileJson, FileText } from 'lucide-react'
import Button from '../common/Button'

const ExportButtons = ({ data, columns, sql }) => {
  const exportToCSV = () => {
    const headers = columns.join(',')
    const rows = data.map(row => row.map(cell => `"${cell}"`).join(','))
    const csv = [headers, ...rows].join('\n')
    
    const blob = new Blob([csv], { type: 'text/csv' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'query_results.csv'
    a.click()
    URL.revokeObjectURL(url)
  }

  const exportToJSON = () => {
    const jsonData = data.map(row => {
      const obj = {}
      columns.forEach((col, index) => {
        obj[col] = row[index]
      })
      return obj
    })
    
    const blob = new Blob([JSON.stringify(jsonData, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'query_results.json'
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="flex justify-end space-x-2">
      <Button variant="outline" size="sm" onClick={exportToCSV}>
        <Download size={14} className="mr-1" />
        CSV
      </Button>
      <Button variant="outline" size="sm" onClick={exportToJSON}>
        <FileJson size={14} className="mr-1" />
        JSON
      </Button>
    </div>
  )
}

export default ExportButtons