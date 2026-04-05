import React, { useEffect, useState } from 'react'
import StatsCard from './StatsCard'
import { Users, Stethoscope, Calendar, DollarSign } from 'lucide-react'
import { getStats } from '../../services/statsService'

const DashboardStats = () => {
  const [stats, setStats] = useState({
    total_patients: 0,
    total_doctors: 0,
    total_appointments: 0,
    total_revenue: 0
  })
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchStats()
  }, [])

  const fetchStats = async () => {
    try {
      const data = await getStats()
      setStats(data)
    } catch (error) {
      console.error('Failed to fetch stats:', error)
    } finally {
      setLoading(false)
    }
  }

  const cards = [
    { title: 'Total Patients', value: stats.total_patients, icon: Users, color: 'blue', change: '+12%' },
    { title: 'Total Doctors', value: stats.total_doctors, icon: Stethoscope, color: 'green', change: '+5%' },
    { title: 'Appointments', value: stats.total_appointments, icon: Calendar, color: 'purple', change: '+8%' },
    { title: 'Total Revenue', value: `₹${(stats.total_revenue / 100000).toFixed(1)}L`, icon: DollarSign, color: 'orange', change: '+15%' }
  ]

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {cards.map((card, index) => (
        <StatsCard key={index} {...card} loading={loading} />
      ))}
    </div>
  )
}

export default DashboardStats