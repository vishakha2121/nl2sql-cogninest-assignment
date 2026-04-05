import React from 'react'
import { Heart, Github, Linkedin, Mail, Sparkles } from 'lucide-react'

const About = () => {
  return (
    <div className="space-y-8">
      <div className="text-center space-y-4">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white">About NL2SQL Assistant</h1>
        <p className="text-gray-600 dark:text-gray-400 max-w-2xl mx-auto">
          An intelligent system that converts natural language questions into SQL queries using advanced AI technology.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
          <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-4">Technology Stack</h2>
          <div className="space-y-3">
            <div><span className="font-semibold">Backend:</span> FastAPI, Vanna AI 2.0, Python</div>
            <div><span className="font-semibold">Frontend:</span> React, Tailwind CSS, Recharts</div>
            <div><span className="font-semibold">LLM:</span> Google Gemini AI</div>
            <div><span className="font-semibold">Database:</span> SQLite</div>
          </div>
        </div>

        <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
          <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-4">Features</h2>
          <div className="space-y-2">
            <div>✓ Natural language to SQL conversion</div>
            <div>✓ SQL validation for security</div>
            <div>✓ Interactive data tables</div>
            <div>✓ Chart visualizations</div>
            <div>✓ Query history tracking</div>
            <div>✓ Export to CSV/JSON</div>
          </div>
        </div>

        <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg md:col-span-2">
          <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-4">Assignment Information</h2>
          <p className="text-gray-600 dark:text-gray-400 mb-4">
            This project was developed as part of the AI/ML Developer Intern assignment for Cogninest AI.
            It demonstrates the ability to integrate Vanna AI 2.0 with FastAPI and create a production-ready NL2SQL system.
          </p>
          <div className="flex justify-center space-x-4 pt-4">
            <a href="#" className="text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white transition">
              <Github size={24} />
            </a>
            <a href="#" className="text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white transition">
              <Linkedin size={24} />
            </a>
            <a href="#" className="text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-white transition">
              <Mail size={24} />
            </a>
          </div>
        </div>
      </div>

      <div className="text-center text-gray-500 dark:text-gray-400 text-sm py-8">
        <p>Made with <Heart size={14} className="inline text-red-500" /> for Cogninest AI Assignment</p>
        <p className="mt-1">Powered by Vanna AI 2.0 and Google Gemini</p>
      </div>
    </div>
  )
}

export default About