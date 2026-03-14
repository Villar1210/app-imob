'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import Navigation from '@/components/Navigation'
import PropertyCard from '@/components/PropertyCard'
import { propertiesAPI } from '@/lib/api'
import { useAuthStore } from '@/lib/auth'

interface Property {
  id: string
  title: string
  type: string
  status: string
  price: number
  description?: string
  created_at: string
}

export default function Dashboard() {
  const router = useRouter()
  const { token, user } = useAuthStore()
  const [properties, setProperties] = useState<Property[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    if (!token) {
      router.push('/')
      return
    }

    const fetchProperties = async () => {
      try {
        const response = await propertiesAPI.list()
        setProperties(response.data)
      } catch (err: any) {
        setError(err.response?.data?.detail || 'Erro ao carregar propriedades')
      } finally {
        setIsLoading(false)
      }
    }

    fetchProperties()
  }, [token, router])

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-lg text-gray-600">Carregando...</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navigation />

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="mb-8">
          <h2 className="text-3xl font-bold text-gray-900">Dashboard</h2>
          <p className="mt-2 text-gray-600">
            Bem-vindo, {user?.name}! Aqui estão suas propriedades.
          </p>
        </div>

        {error && (
          <div className="rounded-md bg-red-50 p-4 mb-6">
            <p className="text-sm font-medium text-red-800">{error}</p>
          </div>
        )}

        {properties.length === 0 ? (
          <div className="bg-white rounded-lg shadow-md p-12 text-center">
            <p className="text-gray-600 mb-4">Nenhuma propriedade cadastrada</p>
            <button className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 transition-colors">
              Adicionar Propriedade
            </button>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {properties.map((property) => (
              <PropertyCard key={property.id} {...property} />
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
