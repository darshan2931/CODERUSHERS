import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { getLearnerPath, LearningPathResponse } from '../services/api';
import RadarChart from '../components/RadarChart';
import RoadmapTimeline from '../components/RoadmapTimeline';

export default function Dashboard() {
  const { user } = useAuth();
  const [data, setData] = useState<LearningPathResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const fetchPath = () => {
    getLearnerPath()
      .then(setData)
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    fetchPath();
  }, []);

  if (loading) return (
    <div className="max-w-7xl mx-auto p-6 space-y-6">
      <div className="h-8 w-64 skeleton" />
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 h-80 skeleton" />
        <div className="h-80 skeleton" />
      </div>
      <div className="h-96 skeleton" />
    </div>
  );

  if (error || !data) return (
    <div className="max-w-7xl mx-auto p-6">
      <div className="glass-card p-12 text-center animate-fade-in">
        <div className="w-20 h-20 rounded-2xl bg-surface-3 flex items-center justify-center mx-auto mb-6">
          <svg className="w-10 h-10 text-gray-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
          </svg>
        </div>
        <h2 className="text-2xl font-bold text-white mb-2">No Profile Yet</h2>
        <p className="text-gray-400 mb-8 max-w-md mx-auto">
          Upload your CV to get started. We'll extract your cybersecurity skills and generate a personalized learning path.
        </p>
        <Link to="/upload" className="btn-primary inline-flex items-center gap-2">
          <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
          </svg>
          Upload Your CV
        </Link>
      </div>
    </div>
  );

  const tierCounts = {
    skip: data.path.skip.length,
    foundation: data.path.foundation.length,
    primary: data.path.primary_path.length,
    stretch: data.path.stretch.length,
  };
  const totalSkills = tierCounts.skip + tierCounts.foundation + tierCounts.primary + tierCounts.stretch;

  return (
    <div className="max-w-7xl mx-auto p-6 space-y-6 animate-fade-in">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white">
            Welcome, <span className="gradient-text">{user?.full_name || user?.username}</span>
          </h1>
          <p className="text-gray-400 mt-1">Here's your cybersecurity career intelligence</p>
        </div>
        <Link to="/upload" className="btn-secondary text-sm hidden sm:inline-flex items-center gap-2">
          <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
          </svg>
          Re-scan CV
        </Link>
      </div>

      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { label: 'Experience', value: data.experience_level, color: 'text-cyber-400', icon: 'M13 10V3L4 14h7v7l9-11h-7z' },
          { label: 'Skills Found', value: totalSkills, color: 'text-neon-green', icon: 'M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z' },
          { label: 'Est. Hours', value: data.total_hours, color: 'text-neon-purple', icon: 'M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z' },
          { label: 'Target Role', value: data.target_role?.title || 'Auto-detect', color: 'text-neon-orange', icon: 'M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z' },
        ].map((stat) => (
          <div key={stat.label} className="glass-card p-5 group hover:border-cyber-500/20 transition-all duration-300">
            <div className="flex items-center gap-2 mb-3">
              <svg className={`w-4 h-4 ${stat.color}`} fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={stat.icon} />
              </svg>
              <span className="text-xs text-gray-500 uppercase tracking-wider font-medium">{stat.label}</span>
            </div>
            <p className={`text-2xl font-bold ${stat.color} capitalize`}>
              {typeof stat.value === 'number' ? stat.value : stat.value}
            </p>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-5 gap-6">
        <div className="lg:col-span-3 glass-card p-6">
          <h2 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <svg className="w-5 h-5 text-cyber-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 3.055A9.001 9.001 0 1020.945 13H11V3.055z" />
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M20.488 9H15V3.512A9.025 9.025 0 0120.488 9z" />
            </svg>
            Domain Proficiency
          </h2>
          <RadarChart domainScores={data.domain_scores} targetRole={data.target_role} />
        </div>

        <div className="lg:col-span-2 glass-card p-6">
          <h2 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <svg className="w-5 h-5 text-neon-green" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
            </svg>
            Learning Tiers
          </h2>
          <div className="space-y-4">
            {[
              { label: 'Skip (Mastered)', count: tierCounts.skip, color: 'bg-neon-green', textColor: 'text-neon-green', desc: 'Already in your toolkit' },
              { label: 'Foundation', count: tierCounts.foundation, color: 'bg-cyber-400', textColor: 'text-cyber-400', desc: 'Build strong fundamentals' },
              { label: 'Primary Path', count: tierCounts.primary, color: 'bg-neon-orange', textColor: 'text-neon-orange', desc: 'Core learning objectives' },
              { label: 'Stretch Goals', count: tierCounts.stretch, color: 'bg-neon-purple', textColor: 'text-neon-purple', desc: 'Advanced challenges' },
            ].map((tier) => (
              <div key={tier.label} className="flex items-center gap-4 p-3 rounded-xl bg-surface-3/50 hover:bg-surface-3 transition-colors">
                <div className={`w-10 h-10 rounded-xl ${tier.color}/10 flex items-center justify-center`}>
                  <span className={`text-lg font-bold ${tier.textColor}`}>{tier.count}</span>
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-white">{tier.label}</p>
                  <p className="text-xs text-gray-500">{tier.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      <div className="glass-card p-6">
        <h2 className="text-lg font-semibold text-white mb-6 flex items-center gap-2">
          <svg className="w-5 h-5 text-neon-orange" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
          </svg>
          Your Learning Path
        </h2>
        <RoadmapTimeline pathData={data.path} pathProgress={data.path_progress} onRefresh={fetchPath} />
      </div>
    </div>
  );
}
