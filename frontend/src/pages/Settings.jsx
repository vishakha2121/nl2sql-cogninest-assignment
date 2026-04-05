import React from 'react'
import SettingsPanel from '../components/settings/SettingsPanel'
import ApiKeyManager from '../components/settings/ApiKeyManager'

const Settings = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Settings</h1>
        <p className="text-gray-600 dark:text-gray-400 mt-1">Configure your application preferences</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <SettingsPanel />
        <ApiKeyManager />
      </div>
    </div>
  )
}

export default Settings