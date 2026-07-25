import { Radar, RadarChart as RechartsRadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Tooltip, Legend } from 'recharts';

interface Props {
  domainScores: Record<string, number>;
  targetRole?: {
    title?: string;
    primary_domain?: string;
    secondary_domains?: string[];
  } | null;
}

const DOMAIN_META: Record<string, { label: string; color: string }> = {
  'Web Security': { label: 'Web', color: '#0ca5eb' },
  'Network Security': { label: 'Network', color: '#00ff88' },
  'DFIR': { label: 'DFIR', color: '#a855f7' },
  'SOC/SIEM': { label: 'SOC', color: '#fb923c' },
  'Threat Hunting': { label: 'Hunting', color: '#f472b6' },
  'Malware/Reverse Engineering': { label: 'Malware', color: '#ef4444' },
};

export default function RadarChartComponent({ domainScores, targetRole }: Props) {
  const primaryDomain = targetRole?.primary_domain;
  const secondaryDomains = targetRole?.secondary_domains || [];

  const data = Object.entries(DOMAIN_META).map(([domain, meta]) => {
    const currentScore = Math.round((domainScores[domain] || 0) * 100);
    
    // Calculate target score for Gap Analysis
    let targetScore = 50;
    if (primaryDomain === domain) {
      targetScore = 90;
    } else if (secondaryDomains.includes(domain)) {
      targetScore = 70;
    } else {
      targetScore = 40;
    }

    return {
      domain: meta.label,
      "Current Level": currentScore,
      "Target Benchmark": targetScore,
      fullMark: 100,
    };
  });

  return (
    <div className="w-full h-[320px]">
      <ResponsiveContainer width="100%" height="100%">
        <RechartsRadarChart data={data} cx="50%" cy="50%" outerRadius="65%">
          <PolarGrid stroke="#1a2435" strokeDasharray="3 3" />
          <PolarAngleAxis
            dataKey="domain"
            tick={{ fill: '#9CA3AF', fontSize: 12, fontWeight: 500 }}
          />
          <PolarRadiusAxis
            angle={30}
            domain={[0, 100]}
            tick={{ fill: '#6B7280', fontSize: 10 }}
            axisLine={false}
          />
          <Tooltip
            contentStyle={{
              backgroundColor: '#141c2b',
              border: '1px solid rgba(255,255,255,0.1)',
              borderRadius: '12px',
              color: '#fff',
              fontSize: '13px',
              boxShadow: '0 10px 30px rgba(0,0,0,0.5)',
            }}
            formatter={(value: number, name: string) => [`${value}%`, name]}
          />
          <Legend wrapperStyle={{ paddingTop: '10px', fontSize: '12px' }} />
          <Radar
            name="Current Level"
            dataKey="Current Level"
            stroke="#0ca5eb"
            fill="#0ca5eb"
            fillOpacity={0.25}
            strokeWidth={2}
          />
          <Radar
            name="Target Benchmark"
            dataKey="Target Benchmark"
            stroke="#fb923c"
            fill="#fb923c"
            fillOpacity={0.1}
            strokeDasharray="4 4"
            strokeWidth={2}
          />
        </RechartsRadarChart>
      </ResponsiveContainer>
    </div>
  );
}
