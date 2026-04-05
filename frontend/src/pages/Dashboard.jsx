import React from 'react'
import DashboardStats from '../components/dashboard/DashboardStats'
import RecentQueries from '../components/dashboard/RecentQueries'
import QuickQuestions from '../components/dashboard/QuickQuestions'
import ActivityChart from '../components/dashboard/ActivityChart'
import PopularQueries from '../components/dashboard/PopularQueries'
import DatabaseOverview from '../components/dashboard/DatabaseOverview'

const Dashboard = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Dashboard</h1>
        <p className="text-gray-600 dark:text-gray-400 mt-1">Overview of your clinic database</p>
      </div>
      
      <DashboardStats />
      
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <ActivityChart />
        </div>
        <div>
          <QuickQuestions />
        </div>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <RecentQueries />
        <div className="space-y-6">
          <PopularQueries />
          <DatabaseOverview />
        </div>
      </div>
    </div>
  )
}

export default Dashboard