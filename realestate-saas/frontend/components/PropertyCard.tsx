'use client'

interface PropertyCardProps {
  id: string
  title: string
  type: string
  status: string
  price: number
  description?: string
}

export default function PropertyCard({
  id,
  title,
  type,
  status,
  price,
  description,
}: PropertyCardProps) {
  const statusColor = status === 'Sale' ? 'bg-green-100 text-green-800' : 'bg-blue-100 text-blue-800'

  return (
    <div className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h3 className="text-lg font-semibold text-gray-900">{title}</h3>
          <p className="text-sm text-gray-600">{description}</p>
        </div>
        <span className={`px-3 py-1 rounded-full text-xs font-medium ${statusColor}`}>
          {status === 'Sale' ? 'Venda' : 'Aluguel'}
        </span>
      </div>

      <div className="grid grid-cols-2 gap-4 mb-4">
        <div>
          <p className="text-xs text-gray-500 uppercase">Tipo</p>
          <p className="text-sm font-medium text-gray-900">{type}</p>
        </div>
        <div>
          <p className="text-xs text-gray-500 uppercase">Preço</p>
          <p className="text-sm font-medium text-gray-900">
            R$ {price.toLocaleString('pt-BR')}
          </p>
        </div>
      </div>

      <button className="w-full bg-blue-600 text-white py-2 rounded-md text-sm font-medium hover:bg-blue-700 transition-colors">
        Ver Detalhes
      </button>
    </div>
  )
}
