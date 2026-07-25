import { useState, useEffect } from 'react'
import RadarChart from '../components/RadarChart'
import PathDisplay from '../components/PathDisplay'
import { getLearnerPath, type LearningPathResponse } from '../services/api'

export default function Dashboard() {
  const [pathData, setPathData] = useState<LearningPathResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchPath = async () => {
      try {
        const data = await getLearnerPath('demo-user-001')
        setPathData(data)
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load data')
      } finally {
        setLoading(false)
      }
    }

    fetchPath()
  }, [])

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-[60vh]">
        <div className="text-gray-400">Loading dashboard...</div>
      </div>
    )
  }

  if (error || !pathData) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <div className="text-gray-400">No learner profile found</div>
        <a
          href="/upload"
          className="px-6 py-3 bg-pwndora-600 hover:bg-pwndora-500 rounded-lg font-semibold transition-colors"
        >
          Upload Your CV
        </a>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold">Dashboard</h1>
        <div className="text-sm text-gray-400">
          User: {pathData.user_id}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
          <h2 className="text-xl font-semibold mb-4 text-pwndora-400">
            Domain Proficiency
          </h2>
          <RadarChart domainScores={pathData.domain_scores} />
        </div>

        <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
          <h2 className="text-xl font-semibold mb-4 text-pwndora-400">
            Learner Profile
          </h2>
          <div className="space-y-4">
            <div>
              <span className="text-gray-400">Experience Level:</span>
              <span className="ml-2 font-semibold capitalize">
                {pathData.experience_level}
              </span>
            </div>
            {pathData.target_role && (
              <div>
                <span className="text-gray-400">Target Role:</span>
                <span className="ml-2 font-semibold">
                  {pathData.target_role.title}
                </span>
              </div>
            )}
            <div>
              <span className="text-gray-400">Estimated Hours:</span>
              <span className="ml-2 font-semibold">{pathData.total_hours}h</span>
            </div>
            <div>
              <span className="text-gray-400">Skills to Skip:</span>
              <span className="ml-2 font-semibold text-green-400">
                {pathData.path.skip.length}
              </span>
            </div>
            <div>
              <span className="text-gray-400">Foundation Skills:</span>
              <span className="ml-2 font-semibold text-blue-400">
                {pathData.path.foundation.length}
              </span>
            </div>
            <div>
              <span className="text-gray-400">Primary Path Skills:</span>
              <span className="ml-2 font-semibold text-yellow-400">
                {pathData.path.primary_path.length}
              </span>
            </div>
            <div>
              <span className="text-gray-400">Stretch Skills:</span>
              <span className="ml-2 font-semibold text-purple-400">
                {pathData.path.stretch.length}
              </span>
            </div>
          </div>
        </div>
      </div>

      <PathDisplay path={pathData.path} totalHours={pathData.total_hours} />
    </div>
  )
}
