interface Props {
  path: {
    skip: string[];
    foundation: string[];
    primary_path: string[];
    stretch: string[];
  };
  totalHours: number;
}

const TIERS = [
  {
    key: 'skip' as const,
    label: 'Skip',
    description: 'Skills you already have',
    icon: 'M5 13l4 4L19 7',
    containerClass: 'bg-neon-green/10',
    iconClass: 'text-neon-green',
    badgeClass: 'bg-neon-green/10 text-neon-green border-neon-green/20',
  },
  {
    key: 'foundation' as const,
    label: 'Foundation',
    description: 'Build strong fundamentals',
    icon: 'M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4',
    containerClass: 'bg-cyber-400/10',
    iconClass: 'text-cyber-400',
    badgeClass: 'bg-cyber-400/10 text-cyber-400 border-cyber-400/20',
  },
  {
    key: 'primary_path' as const,
    label: 'Primary Path',
    description: 'Core learning objectives',
    icon: 'M13 7h8m0 0v8m0-8l-8 8-4-4-6 6',
    containerClass: 'bg-neon-orange/10',
    iconClass: 'text-neon-orange',
    badgeClass: 'bg-neon-orange/10 text-neon-orange border-neon-orange/20',
  },
  {
    key: 'stretch' as const,
    label: 'Stretch Goals',
    description: 'Advanced challenges',
    icon: 'M13 10V3L4 14h7v7l9-11h-7z',
    containerClass: 'bg-neon-purple/10',
    iconClass: 'text-neon-purple',
    badgeClass: 'bg-neon-purple/10 text-neon-purple border-neon-purple/20',
  },
];

export default function PathDisplay({ path }: Props) {
  return (
    <div className="space-y-6">
      {TIERS.map((tier) => {
        const skills = path[tier.key] || [];
        return (
          <div key={tier.key} className="group">
            <div className="flex items-center gap-3 mb-3">
              <div className={`w-8 h-8 rounded-lg ${tier.containerClass} flex items-center justify-center`}>
                <svg className={`w-4 h-4 ${tier.iconClass}`} fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={tier.icon} />
                </svg>
              </div>
              <div>
                <h3 className="text-sm font-semibold text-white">{tier.label}</h3>
                <p className="text-xs text-gray-500">{tier.description}</p>
              </div>
              <span className={`ml-auto badge ${tier.badgeClass}`}>
                {skills.length} {skills.length === 1 ? 'skill' : 'skills'}
              </span>
            </div>

            {skills.length > 0 ? (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2 ml-11">
                {skills.map((skill) => (
                  <div
                    key={skill}
                    className="px-4 py-2.5 rounded-xl bg-surface-3/50 border border-white/5 text-sm text-gray-300 hover:bg-surface-3 hover:border-white/10 transition-all duration-200 truncate"
                  >
                    {skill}
                  </div>
                ))}
              </div>
            ) : (
              <p className="ml-11 text-sm text-gray-600 italic">No skills in this tier</p>
            )}
          </div>
        );
      })}
    </div>
  );
}
