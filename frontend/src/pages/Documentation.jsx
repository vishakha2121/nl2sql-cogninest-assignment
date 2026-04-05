import React from 'react'
import { Book, Code, Database, HelpCircle } from 'lucide-react'

const Documentation = () => {
  const sections = [
    {
      title: 'Getting Started',
      icon: Book,
      content: 'Simply type your question in natural language. For example: "How many patients do we have?" or "Show me top 5 patients by spending".'
    },
    {
      title: 'Example Queries',
      icon: Code,
      content: '• Patient counts and lists\n• Revenue analysis\n• Doctor performance\n• Appointment statistics\n• Invoice tracking'
    },
    {
      title: 'Database Schema',
      icon: Database,
      content: 'The database contains 5 tables: patients, doctors, appointments, treatments, and invoices with proper relationships.'
    },
    {
      title: 'Tips & Tricks',
      icon: HelpCircle,
      content: '• Be specific in your questions\n• Use natural language like "show me", "list", "count"\n• Ask about trends like "monthly", "by doctor"'
    }
  ]

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Documentation</h1>
        <p className="text-gray-600 dark:text-gray-400 mt-1">Learn how to use the NL2SQL Assistant effectively</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {sections.map((section, index) => {
          const Icon = section.icon
          return (
            <div key={index} className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
              <div className="flex items-center space-x-3 mb-4">
                <div className="w-10 h-10 bg-blue-100 dark:bg-blue-900/30 rounded-lg flex items-center justify-center">
                  <Icon className="text-blue-600 dark:text-blue-400" size={20} />
                </div>
                <h3 className="text-lg font-semibold text-gray-900 dark:text-white">{section.title}</h3>
              </div>
              <p className="text-gray-600 dark:text-gray-400 whitespace-pre-line">{section.content}</p>
            </div>
          )
        })}
      </div>

      <div className="bg-blue-50 dark:bg-blue-900/20 rounded-xl p-6">
        <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">Need Help?</h3>
        <p className="text-gray-600 dark:text-gray-400">
          Try these example questions to get started:
        </p>
        <ul className="mt-4 space-y-2 text-gray-600 dark:text-gray-400">
          <li>• "How many patients do we have?"</li>
          <li>• "Show me top 5 patients by total spending"</li>
          <li>• "What is the total revenue?"</li>
          <li>• "Show revenue by doctor"</li>
          <li>• "Which doctor has the most appointments?"</li>
        </ul>
      </div>
    </div>
  )
}

export default Documentation