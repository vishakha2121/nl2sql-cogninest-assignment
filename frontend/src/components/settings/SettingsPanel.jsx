import React, { useState } from 'react'
import { Save } from 'lucide-react'
import Button from '../common/Button'
import Input from '../common/Input'

const SettingsPanel = () => {
  const [settings, setSettings] = useState({
    apiUrl: localStorage.getItem('apiUrl') || 'http://localhost:8000',
    theme: localStorage.getItem('theme') || 'light',
    autoExecute: localStorage.getItem('autoExecute') === 'true' || true,
    maxResults: localStorage.getItem('maxResults') || '100'
  })

  const handleChange = (key, value) => {
    setSettings(prev => ({ ...prev, [key]: value }))
  }

  const handleSave = () => {
    localStorage.setItem('apiUrl', settings.apiUrl)
    localStorage.setItem('theme', settings.theme)
    localStorage.setItem('autoExecute', settings.autoExecute)
    localStorage.setItem('maxResults', settings.maxResults)
    
    // Apply theme
    if (settings.theme === 'dark') {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
    
    alert('Settings saved successfully!')
  }

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg">
        <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-6">Settings</h2>
        
        <div className="space-y-4">
          <Input
            label="API URL"
            value={settings.apiUrl}
            onChange={(e) => handleChange('apiUrl', e.target.value)}
            placeholder="http://localhost:8000"
          />
          
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">Theme</label>
            <select
              value={settings.theme}
              onChange={(e) => handleChange('theme', e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 dark:border-gray-700 rounded-lg bg-white dark:bg-gray-800 text-gray-900 dark:text-white"
            >
              <option value="light">Light</option>
              <option value="dark">Dark</option>
            </select>
          </div>
          
          <div>
            <label className="flex items-center space-x-2">
              <input
                type="checkbox"
                checked={settings.autoExecute}
                onChange={(e) => handleChange('autoExecute', e.target.checked)}
                className="rounded border-gray-300 text-blue-500 focus:ring-blue-500"
              />
              <span className="text-sm text-gray-700 dark:text-gray-300">Auto-execute queries</span>
            </label>
          </div>
          
          <Input
            label="Max Results per Query"
            type="number"
            value={settings.maxResults}
            onChange={(e) => handleChange('maxResults', e.target.value)}
            placeholder="100"
          />
          
          <Button onClick={handleSave} variant="primary" className="w-full">
            <Save size={18} className="mr-2" />
            Save Settings
          </Button>
        </div>
      </div>
    </div>
  )
}

export default SettingsPanel