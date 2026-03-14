'use client'

import { useRouter } from 'next/navigation'
import { useAuthStore } from '@/lib/auth'

export default function Navigation() {
  const router = useRouter()
  const { user, logout } = useAuthStore()

  const handleLogout = () => {
    logout()
    router.push('/')
  }

  return (
    <nav className="bg-white shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center">
            <h1 className="text-xl font-bold text-gray-900">Real Estate SaaS</h1>
          </div>

          {user && (
            <div className="flex items-center space-x-4">
              <div className="text-sm text-gray-600">
                <p className="font-medium">{user.name}</p>
                <p className="text-xs">{user.email}</p>
              </div>
              <button
                onClick={handleLogout}
                className="px-4 py-2 text-sm font-medium text-white bg-red-600 rounded-md hover:bg-red-700 transition-colors"
              >
                Sair
              </button>
            </div>
          )}
        </div>
      </div>
    </nav>
  )
}
