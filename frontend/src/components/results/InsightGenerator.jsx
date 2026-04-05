import React from 'react'
import { Lightbulb } from 'lucide-react'

const InsightGenerator = ({ data, columns }) => {
  if (!data || data.length === 0) return null

  const generateInsights = () => {
    const insights = []
    
    // Find numeric columns
    const numericCols = []
    columns.forEach((col, idx) => {
      if (typeof data[0][idx] === 'number') {
        numericCols.push({ name: col, index: idx })
      }
    })
    
    if (numericCols.length > 0) {
      numericCols.forEach(col => {
        const values = data.map(row => row[col.index])
        const max = Math.max(...values)
        const min = Math.min(...values)
        const avg = values.reduce((a, b) => a + b, 0) / values.length
        
        insights.push({
          title: `${col.name} Analysis`,
          content: `Maximum: ${max.toFixed(2)}, Minimum: ${min.toFixed(2)}, Average: ${avg.toFixed(2)}`
        })
      })
    }
    
    return insights
  }

  const insights = generateInsights()

  if (insights.length === 0) return null

  return (
    <div className="bg-purple-50 dark:bg-purple-900/20 border border-purple-200 dark:border-purple-800 rounded-lg p-4">
      <div className="flex items-center space-x-2 mb-3">
        <Lightbulb className="text-purple-500" size={20} />
        <h3 className="font-semibold text-purple-800 dark:text-purple-200">Key Insights</h3>
      </div>
      <div className="space-y-2">
        {insights.map((insight, index) => (
          <div key={index} className="text-sm text-purple-700 dark:text-purple-300">
            <strong>{insight.title}:</strong> {insight.content}
          </div>
        ))}
      </div>
    </div>
  )
}

export default InsightGenerator