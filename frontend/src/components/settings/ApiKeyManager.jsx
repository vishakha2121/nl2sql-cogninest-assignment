import React, { useState } from 'react'
import { Key, Eye, EyeOff } from 'lucide-react'
import Button from '../common/Button'
import Input from '../common/Input'

const ApiKeyManager = () => {
  const [showKey, setShowKey] = useState(false)
  const [apiKey, setApiKey] = useState(localStorage.getItem('apiKey') || '')

  const handleSave = () => {
    localStorage.setItem('apiKey', apiKey)
    alert('API Key saved successfully!')
  }

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
      <div className="flex items-center space-x-2 mb-4">
        <Key className="text-blue-500" size={20} />
        <h3 className="text-lg font-semibold text-gray-900 dark:text-white">API Key Management</h3>
      </div>
      
      <div className="space-y-4">
        <div className="relative">
          <Input
            label="Google Gemini API Key"
            type={showKey ? 'text' : 'password'}
            value={apiKey}
            onChange={(e) => setApiKey(e.target.value)}
            placeholder="Enter your API key"
          />
          <button
            onClick={() => setShowKey(!showKey)}
            className="absolute right-3 top-9 text-gray-500 hover:text-gray-700"
          >
            {showKey ? <EyeOff size={18} /> : <Eye size={18} />}
          </button>
        </div>
        
        <Button onClick={handleSave} variant="primary" className="w-full">
          Save API Key
        </Button>
        
        <p className="text-xs text-gray-500 dark:text-gray-400 text-center mt-2">
          Get your API key from <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener noreferrer" className="text-blue-500 hover:underline">Google AI Studio</a>
        </p>
      </div>
    </div>
  )
}

export default ApiKeyManager