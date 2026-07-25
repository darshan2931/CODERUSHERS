import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import CVUpload from '../components/CVUpload';
import RadarChart from '../components/RadarChart';
import { CVParseResponse } from '../services/api';

export default function Upload() {
  const [result, setResult] = useState<CVParseResponse | null>(null);
  const navigate = useNavigate();

  return (
    <div className="max-w-7xl mx-auto p-6 animate-fade-in">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white">
          <span className="gradient-text">Scan</span> Your CV
        </h1>
        <p className="text-gray-400 mt-1">Upload your resume and we'll map your cybersecurity skills</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div>
          <CVUpload onComplete={setResult} />
        </div>

        <div className="space-y-6">
          {result && (
            <div className="animate-slide-up space-y-6">
              <div className="glass-card p-6">
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-lg font-semibold text-white">Extracted Skills</h3>
                  <span className="badge-blue">{result.skills.length} found</span>
                </div>
                <div className="space-y-2 max-h-64 overflow-y-auto pr-2">
                  {result.skills.map((skill) => (
                    <div key={skill.skill_id} className="flex items-center justify-between p-3 rounded-xl bg-surface-3/50 hover:bg-surface-3 transition-colors">
                      <div className="flex items-center gap-3 min-w-0">
                        <div className="w-2 h-2 rounded-full bg-cyber-400 flex-shrink-0" />
                        <div className="min-w-0">
                          <p className="text-sm font-medium text-white truncate">{skill.name}</p>
                          <p className="text-xs text-gray-500">{skill.domain}</p>
                        </div>
                      </div>
                      <span className={`badge ${skill.difficulty === 'beginner' ? 'badge-green' : skill.difficulty === 'intermediate' ? 'badge-blue' : 'badge-purple'}`}>
                        {skill.confidence > 0 ? `${Math.round(skill.confidence * 100)}%` : skill.difficulty}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              {result.certifications.length > 0 && (
                <div className="glass-card p-6">
                  <h3 className="text-lg font-semibold text-white mb-4">Certifications</h3>
                  <div className="flex flex-wrap gap-2">
                    {result.certifications.map((cert) => (
                      <span key={cert.id} className="badge-orange">{cert.full_name}</span>
                    ))}
                  </div>
                </div>
              )}

              {Object.keys(result.domain_scores).length > 0 && (
                <div className="glass-card p-6">
                  <h3 className="text-lg font-semibold text-white mb-4">Domain Breakdown</h3>
                  <RadarChart domainScores={result.domain_scores} />
                </div>
              )}

              <button onClick={() => navigate('/')} className="btn-primary w-full flex items-center justify-center gap-2">
                <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                </svg>
                View Full Learning Path
              </button>
            </div>
          )}

          {!result && (
            <div className="glass-card p-12 text-center">
              <div className="w-16 h-16 rounded-2xl bg-surface-3 flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-gray-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01" />
                </svg>
              </div>
              <p className="text-gray-500">Results will appear here once your CV is analyzed</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
