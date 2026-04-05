import { downloadFile } from './helpers'

export const exportToCSV = (data, columns, filename = 'export.csv') => {
  const headers = columns.join(',')
  const rows = data.map(row => 
    row.map(cell => {
      const cellStr = String(cell ?? '')
      return cellStr.includes(',') ? `"${cellStr}"` : cellStr
    }).join(',')
  )
  const csv = [headers, ...rows].join('\n')
  downloadFile(csv, filename, 'text/csv')
}

export const exportToJSON = (data, columns, filename = 'export.json') => {
  const jsonData = data.map(row => {
    const obj = {}
    columns.forEach((col, index) => {
      obj[col] = row[index]
    })
    return obj
  })
  const json = JSON.stringify(jsonData, null, 2)
  downloadFile(json, filename, 'application/json')
}

export const exportToMarkdown = (data, columns, filename = 'export.md') => {
  let markdown = '| ' + columns.join(' | ') + ' |\n'
  markdown += '|' + columns.map(() => '---').join('|') + '|\n'
  data.forEach(row => {
    markdown += '| ' + row.map(cell => String(cell ?? '-')).join(' | ') + ' |\n'
  })
  downloadFile(markdown, filename, 'text/markdown')
}