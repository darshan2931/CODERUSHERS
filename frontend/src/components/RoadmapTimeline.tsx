import { useState, useEffect } from 'react';
import {
  CheckCircle2, Circle, Lock, PlayCircle, ExternalLink,
  ChevronDown, ChevronRight, Clock, Zap, BookOpen
} from 'lucide-react';
import { getSkillDetails, toggleRoadmapStep } from '../services/api';

const STATUS_CONFIG = {
  completed: { label: 'Completed', dot: 'bg-emerald-500', icon: CheckCircle2, iconCls: 'text-emerald-500', border: 'border-emerald-500/30' },
  'in-progress': { label: 'In Progress', dot: 'bg-blue-500 animate-pulse', icon: PlayCircle, iconCls: 'text-blue-500', border: 'border-blue-500/40' },
  available: { label: 'Available', dot: 'bg-zinc-500', icon: Circle, iconCls: 'text-zinc-400', border: 'border-zinc-700' },
  locked: { label: 'Locked', dot: 'bg-zinc-800', icon: Lock, iconCls: 'text-zinc-700', border: 'border-zinc-800' },
};

const RESOURCE_ICON: Record<string, string> = {
  video: '▶', article: '📄', lab: '⚗️', book: '📖', course: '🎓',
};

function NodeCard({ 
  skillName, 
  status, 
  onToggle 
}: { 
  skillName: string; 
  status: string; 
  onToggle: (name: string) => void 
}) {
  const [open, setOpen] = useState(status === 'in-progress');
  const [details, setDetails] = useState<any>(null);
  
  const cfg = STATUS_CONFIG[status as keyof typeof STATUS_CONFIG] || STATUS_CONFIG.available;
  const Icon = cfg.icon;
  const locked = status === 'locked';

  useEffect(() => {
    if ((open || status === 'in-progress') && !details && !locked) {
      getSkillDetails(skillName).then(setDetails).catch(console.error);
    }
  }, [open, status, skillName, details, locked]);

  return (
    <div className={`relative ${locked ? 'opacity-50' : ''}`}>
      <div
        className={`relative z-10 surface border ${cfg.border} transition-all duration-200 rounded-lg ${!locked ? 'hover:border-white/[0.12] cursor-pointer' : ''} ${status === 'in-progress' ? 'bg-[#111318]' : 'bg-[#09090b]'}`}
        onClick={() => !locked && setOpen(o => !o)}
      >
        <div className="p-4 flex items-center gap-4">
          {/* Status icon */}
          <div className={`w-9 h-9 rounded-full border-2 flex items-center justify-center flex-shrink-0 ${cfg.border} bg-[#09090b]`}>
            <Icon className={`w-4 h-4 ${cfg.iconCls}`} />
          </div>

          {/* Content */}
          <div className="flex-1 min-w-0">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="text-sm font-semibold text-[#fafafa]">{skillName}</span>
              {status === 'in-progress' && <span className="px-2 py-0.5 rounded text-[10px] font-medium bg-blue-500/10 text-blue-400 border border-blue-500/20">Current</span>}
            </div>
            {details && (
              <div className="flex items-center gap-3 mt-1">
                <span className="text-xs text-zinc-500 flex items-center gap-1">
                  <Clock className="w-3 h-3" />{details.difficulty}
                </span>
                <span className="text-xs text-zinc-500 flex items-center gap-1">
                  <Zap className="w-3 h-3" />{details.domain}
                </span>
              </div>
            )}
          </div>

          {/* Toggle */}
          {!locked && (
            <div className="text-zinc-600">
              {open ? <ChevronDown className="w-4 h-4" /> : <ChevronRight className="w-4 h-4" />}
            </div>
          )}
        </div>

        {/* Expanded */}
        {open && !locked && details && (
          <div className="px-4 pb-4 border-t border-white/[0.06] pt-4 space-y-4">
            <div className="flex flex-wrap gap-1.5 mb-2">
              {(details.matched_keywords || []).map((k: string) => (
                <span key={k} className="px-2 py-1 rounded-md text-[10px] font-medium bg-white/5 text-zinc-300 border border-white/10">{k}</span>
              ))}
            </div>

            {(details.mocked_resources || []).length > 0 && (
              <div>
                <p className="text-xs font-medium text-zinc-500 mb-2 flex items-center gap-1.5">
                  <BookOpen className="w-3.5 h-3.5" /> Recommended Resources
                </p>
                <div className="space-y-1.5">
                  {(details.mocked_resources || []).map((r: any) => (
                    <a
                      key={r.id} href={r.url} target="_blank" rel="noreferrer"
                      className="flex items-center gap-3 p-2.5 rounded-lg bg-white/[0.03] hover:bg-white/[0.06] border border-white/[0.06] transition-colors group"
                      onClick={e => e.stopPropagation()}
                    >
                      <span className="text-sm">{RESOURCE_ICON[r.type] || '📄'}</span>
                      <div className="flex-1 min-w-0">
                        <span className="text-xs font-medium text-zinc-300 group-hover:text-[#fafafa] transition-colors">{r.title}</span>
                        <div className="flex items-center gap-2 mt-0.5">
                          <span className="text-[10px] text-zinc-600 capitalize">{r.type}</span>
                          {r.free && <span className="text-[10px] text-emerald-500">Free</span>}
                        </div>
                      </div>
                      <ExternalLink className="w-3.5 h-3.5 text-zinc-700 group-hover:text-zinc-400 transition-colors" />
                    </a>
                  ))}
                </div>
              </div>
            )}

            <div className="pt-2">
              {status === 'in-progress' && (
                <button 
                  onClick={(e) => { e.stopPropagation(); onToggle(skillName); }}
                  className="flex items-center gap-2 px-4 py-2 rounded-lg bg-blue-500 hover:bg-blue-600 text-white text-sm font-medium transition-colors"
                >
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  Mark Complete
                </button>
              )}
              {status === 'available' && (
                <button 
                  onClick={(e) => { e.stopPropagation(); onToggle(skillName); }}
                  className="flex items-center gap-2 px-4 py-2 rounded-lg bg-white/[0.06] hover:bg-white/[0.10] text-zinc-300 text-sm font-medium border border-white/[0.08] transition-colors"
                >
                  <PlayCircle className="w-3.5 h-3.5" />
                  Start Module
                </button>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default function RoadmapTimeline({ 
  pathData, 
  pathProgress, 
  onRefresh 
}: { 
  pathData: any; 
  pathProgress: Record<string, string>; 
  onRefresh: () => void; 
}) {
  const tiers = [
    { name: 'Skip (Mastered)', color: 'text-neon-green', items: pathData.skip || [] },
    { name: 'Foundation', color: 'text-cyber-400', items: pathData.foundation || [] },
    { name: 'Primary Path', color: 'text-neon-orange', items: pathData.primary_path || [] },
    { name: 'Stretch Goals', color: 'text-neon-purple', items: pathData.stretch || [] }
  ].filter(t => t.items.length > 0);

  const handleToggle = async (skillName: string) => {
    try {
      await toggleRoadmapStep(skillName);
      onRefresh();
    } catch (e) {
      console.error('Failed to toggle', e);
    }
  };

  return (
    <div className="space-y-4 max-w-3xl mx-auto py-6">
      <div className="mb-6">
        <h2 className="text-xl font-bold text-white">Your Learning Journey</h2>
        <p className="text-sm text-zinc-400 mt-1">Follow this sequential roadmap to master your target role.</p>
      </div>
      
      <div className="relative pb-12">
        {/* Continuous background line */}
        <div className="absolute left-[35px] top-2 bottom-0 w-px bg-zinc-800 z-0"></div>
        
        <div className="space-y-8 relative z-10">
          {tiers.map((tier) => (
            <div key={tier.name} className="space-y-4">
              <h3 className={`text-sm font-semibold uppercase tracking-wider pl-12 flex items-center gap-2 ${tier.color}`}>
                {tier.name}
              </h3>
              <div className="space-y-4 pl-4">
                {tier.items.map((skillName: string) => (
                  <NodeCard 
                    key={skillName} 
                    skillName={skillName} 
                    status={pathProgress[skillName] || 'locked'} 
                    onToggle={handleToggle}
                  />
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
