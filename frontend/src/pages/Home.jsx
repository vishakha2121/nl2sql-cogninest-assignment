import React from 'react'
import { useNavigate } from 'react-router-dom'
import { MessageSquare, Database, Sparkles, Shield, ArrowRight, Zap, Brain, BarChart3 } from 'lucide-react'
import Button from '../components/common/Button'

const Home = () => {
  const navigate = useNavigate()

  const features = [
    { icon: MessageSquare, title: 'Natural Language', description: 'Ask questions in plain English, no SQL knowledge required' },
    { icon: Zap, title: 'Instant Results', description: 'Get SQL queries and data results in real-time' },
    { icon: Brain, title: 'AI Powered', description: 'Powered by Google Gemini AI and Vanna 2.0' },
    { icon: BarChart3, title: 'Visualizations', description: 'Automatic charts and insights from your data' },
    { icon: Shield, title: 'Secure', description: 'SQL validation ensures only SELECT queries are executed' },
    { icon: Database, title: 'Multiple Tables', description: 'Query across patients, doctors, appointments and more' }
  ]

  return (
    <div className="space-y-16">
      {/* Hero Section */}
      <div className="text-center space-y-6 animate-fade-in">
        <div className="inline-flex items-center px-3 py-1 rounded-full bg-blue-100 dark:bg-blue-900/30 text-blue-700 dark:text-blue-300 text-sm">
          <Sparkles size={14} className="mr-1" />
          <span>Powered by Vanna AI 2.0 + Gemini</span>
        </div>
        
        <h1 className="text-5xl md:text-6xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
          Convert Natural Language to SQL
        </h1>
        
        <p className="text-xl text-gray-600 dark:text-gray-400 max-w-2xl mx-auto">
          Ask questions about your clinic database in plain English and get instant SQL results, charts, and insights.
        </p>
        
        <div className="flex justify-center space-x-4">
          <Button onClick={() => navigate('/chat')} variant="primary" size="lg">
            Start Chatting
            <ArrowRight size={18} className="ml-2" />
          </Button>
          <Button onClick={() => navigate('/dashboard')} variant="outline" size="lg">
            View Dashboard
          </Button>
        </div>
      </div>

      {/* Stats Section */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
        {[
          { label: 'Patients', value: '200+' },
          { label: 'Doctors', value: '15' },
          { label: 'Appointments', value: '500+' },
          { label: 'Revenue', value: '₹50L+' }
        ].map((stat, index) => (
          <div key={index} className="text-center p-6 bg-white dark:bg-gray-800 rounded-xl shadow-lg">
            <p className="text-2xl font-bold text-gray-900 dark:text-white">{stat.value}</p>
            <p className="text-sm text-gray-500 dark:text-gray-400">{stat.label}</p>
          </div>
        ))}
      </div>

      {/* Features Section */}
      <div className="space-y-6">
        <h2 className="text-3xl font-bold text-center text-gray-900 dark:text-white">Features</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feature, index) => {
            const Icon = feature.icon
            return (
              <div key={index} className="p-6 bg-white dark:bg-gray-800 rounded-xl shadow-lg hover:shadow-xl transition-all duration-300">
                <div className="w-12 h-12 bg-blue-100 dark:bg-blue-900/30 rounded-lg flex items-center justify-center mb-4">
                  <Icon className="text-blue-600 dark:text-blue-400" size={24} />
                </div>
                <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">{feature.title}</h3>
                <p className="text-gray-600 dark:text-gray-400">{feature.description}</p>
              </div>
            )
          })}
        </div>
      </div>

      {/* CTA Section */}
      <div className="bg-gradient-to-r from-blue-600 to-purple-600 rounded-2xl p-8 text-center text-white">
        <h2 className="text-2xl font-bold mb-4">Ready to try it out?</h2>
        <p className="mb-6 opacity-90">Start asking questions about your clinic data now!</p>
        <Button onClick={() => navigate('/chat')} variant="secondary" size="lg" className="bg-white text-blue-600 hover:bg-gray-100">
          Get Started
          <ArrowRight size={18} className="ml-2" />
        </Button>
      </div>
    </div>
  )
}

export default Home