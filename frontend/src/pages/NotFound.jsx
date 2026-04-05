import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Home, ArrowLeft } from 'lucide-react'
import Button from '../components/common/Button'

const NotFound = () => {
  const navigate = useNavigate()

  return (
    <div className="flex flex-col items-center justify-center text-center py-16">
      <div className="text-9xl font-bold text-gray-200 dark:text-gray-800">404</div>
      <h1 className="text-3xl font-bold text-gray-900 dark:text-white mt-4">Page Not Found</h1>
      <p className="text-gray-600 dark:text-gray-400 mt-2">The page you're looking for doesn't exist or has been moved.</p>
      <div className="flex space-x-4 mt-8">
        <Button onClick={() => navigate(-1)} variant="outline">
          <ArrowLeft size={18} className="mr-2" />
          Go Back
        </Button>
        <Button onClick={() => navigate('/')} variant="primary">
          <Home size={18} className="mr-2" />
          Go Home
        </Button>
      </div>
    </div>
  )
}

export default NotFound