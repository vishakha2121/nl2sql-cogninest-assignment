import React from 'react'
import SQLDisplay from './SQLDisplay'
import DataTable from './DataTable'
import ChartDisplay from './ChartDisplay'
import SummaryCard from './SummaryCard'
import ExportButtons from './ExportButtons'

const ResultDisplay = ({ result, isLoading }) => {
  if (isLoading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    )
  }

  if (!result) return null

  return (
    <div className="space-y-4 animate-fade-in">
      {/* Summary */}
      <SummaryCard message={result.message} rowCount={result.row_count} />
      
      {/* SQL Query */}
      {result.sql_query && <SQLDisplay sql={result.sql_query} />}
      
      {/* Chart */}
      {result.chart && <ChartDisplay chartData={result.chart} chartType={result.chart_type} />}
      
      {/* Data Table */}
      {result.rows && result.rows.length > 0 && (
        <>
          <DataTable columns={result.columns} rows={result.rows} />
          <ExportButtons data={result.rows} columns={result.columns} sql={result.sql_query} />
        </>
      )}
      
      {/* No Results */}
      {result.rows && result.rows.length === 0 && (
        <div className="bg-yellow-50 dark:bg-yellow-900/20 border border-yellow-200 dark:border-yellow-800 rounded-lg p-4 text-center">
          <p className="text-yellow-800 dark:text-yellow-200">No data found for your query.</p>
        </div>
      )}
    </div>
  )
}

export default ResultDisplay