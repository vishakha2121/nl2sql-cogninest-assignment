import React, { useState } from 'react'
import { Copy, Check } from 'lucide-react'
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter'
import { vscDarkPlus } from 'react-syntax-highlighter/dist/esm/styles/prism'

const SQLDisplay = ({ sql }) => {
  const [copied, setCopied] = useState(false)

  const copyToClipboard = () => {
    navigator.clipboard.writeText(sql)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  return (
    <div className="bg-gray-900 rounded-lg overflow-hidden">
      <div className="flex justify-between items-center px-4 py-2 bg-gray-800">
        <span className="text-sm font-medium text-gray-300">Generated SQL Query</span>
        <button onClick={copyToClipboard} className="text-gray-400 hover:text-white transition">
          {copied ? <Check size={16} /> : <Copy size={16} />}
        </button>
      </div>
      <SyntaxHighlighter language="sql" style={vscDarkPlus} className="!m-0">
        {sql}
      </SyntaxHighlighter>
    </div>
  )
}

export default SQLDisplay