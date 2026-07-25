interface PathDisplayProps {
  path: {
    skip: string[]
    foundation: string[]
    primary_path: string[]
    stretch: string[]
  }
  totalHours: number
}

const tierConfig = {
  skip: {
    label: 'Skip',
    description: 'Skills you already have',
    color: 'bg-green-900/50 border-green-700 text-green-200',
    badge: 'bg-green-700',
  },
  foundation: {
    label: 'Foundation',
    description: 'Basic skills to reinforce',
    color: 'bg-blue-900/50 border-blue-700 text-blue-200',
    badge: 'bg-blue-700',
  },
  primary_path: {
    label: 'Primary Path',
    description: 'Core learning objectives',
    color: 'bg-yellow-900/50 border-yellow-700 text-yellow-200',
    badge: 'bg-yellow-700',
  },
  stretch: {
    label: 'Stretch',
    description: 'Advanced skills to aspire to',
    color: 'bg-purple-900/50 border-purple-700 text-purple-200',
    badge: 'bg-purple-700',
  },
}

export default function PathDisplay({ path, totalHours }: PathDisplayProps) {
  return (
    <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
      <h2 className="text-xl font-semibold mb-2 text-pwndora-400">Your Learning Path</h2>
      <p className="text-gray-400 mb-6">Estimated completion: {totalHours} hours</p>

      <div className="space-y-4">
        {(Object.entries(tierConfig) as [keyof typeof tierConfig, typeof tierConfig[keyof typeof tierConfig]][]).map(
          ([tier, config]) => (
            <div key={tier} className={`rounded-lg border p-4 ${config.color}`}>
              <div className="flex items-center gap-2 mb-2">
                <span className={`px-2 py-1 rounded text-xs font-semibold ${config.badge}`}>
                  {config.label}
                </span>
                <span className="text-sm opacity-75">{config.description}</span>
              </div>
              {path[tier].length > 0 ? (
                <ul className="space-y-1">
                  {path[tier].map((skill, idx) => (
                    <li key={idx} className="text-sm flex items-center gap-2">
                      <span className="w-1.5 h-1.5 rounded-full bg-current opacity-50" />
                      {skill}
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="text-sm opacity-50 italic">No skills in this tier</p>
              )}
            </div>
          )
        )}
      </div>
    </div>
  )
}
