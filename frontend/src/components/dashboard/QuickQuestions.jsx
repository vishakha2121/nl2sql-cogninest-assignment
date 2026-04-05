import React from 'react'
import { useNavigate } from 'react-router-dom'
import { MessageSquare } from 'lucide-react'

const QuickQuestions = () => {
  const navigate = useNavigate()

  const questions = [
    "How many patients do we have?",
    "Show me top 5 patients by spending",
    "What is total revenue?",
    "Show revenue by doctor",
    "Which doctor has most appointments?",
    "How many cancelled appointments last month?"
  ]

  const handleQuestionClick = (question) => {
    navigate('/chat', { state: { question } })
  }

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">Quick Questions</h3>
      <div className="space-y-2">
        {questions.map((question, index) => (
          <button
            key={index}
            onClick={() => handleQuestionClick(question)}
            className="w-full text-left px-4 py-2 text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg transition flex items-center space-x-2"
          >
            <MessageSquare size={16} className="text-blue-500" />
            <span className="text-sm">{question}</span>
          </button>
        ))}
      </div>
    </div>
  )
}

export default QuickQuestions