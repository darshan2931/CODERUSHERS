import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import CVUpload from '../components/CVUpload'
import RadarChart from '../components/RadarChart'
import { type CVParseResponse } from '../services/api'

export default function Upload() {
  const navigate = useNavigate()
  const [parseResult, setParseResult] = useState<CVParseResponse | null>(null)

  const handleParseComplete = (data: CVParseResponse) => {
    setParseResult(data)
  }

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Upload CV</h1>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <CVUpload onParseComplete={handleParseComplete} />

        {parseResult && (
          <div className="space-y-6">
            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-semibold mb-4 text-pwndora-400">
                Extracted Skills
              </h2>
              {parseResult.skills.length > 0 ? (
                <div className="space-y-2">
                  {parseResult.skills.map((skill) => (
                    <div
                      key={skill.skill_id}
                      className="flex items-center justify-between p-2 bg-gray-700/50 rounded"
                    >
                      <div>
                        <span className="font-medium">{skill.name}</span>
                        <span className="ml-2 text-sm text-gray-400">
                          ({skill.domain})
                        </span>
                      </div>
                      <span className="text-sm text-pwndora-400">
                        {Math.round(skill.confidence * 100)}%
                      </span>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-gray-400">No skills extracted</p>
              )}
            </div>

            <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
              <h2 className="text-xl font-semibold mb-4 text-pwndora-400">
                Domain Proficiency
              </h2>
              <RadarChart domainScores={parseResult.domain_scores} />
            </div>

            {parseResult.certifications.length > 0 && (
              <div className="bg-gray-800 rounded-lg p-6 border border-gray-700">
                <h2 className="text-xl font-semibold mb-4 text-pwndora-400">
                  Certifications
                </h2>
                <div className="flex flex-wrap gap-2">
                  {parseResult.certifications.map((cert) => (
                    <span
                      key={cert.id}
                      className="px-3 py-1 bg-pwndora-900/50 border border-pwndora-700 rounded-full text-sm"
                    >
                      {cert.name}
                    </span>
                  ))}
                </div>
              </div>
            )}

            <button
              onClick={() => navigate('/')}
              className="w-full py-3 px-4 bg-pwndora-600 hover:bg-pwndora-500 rounded-lg font-semibold transition-colors"
            >
              View Full Learning Path
            </button>
          </div>
        )}
      </div>
    </div>
  )
}
