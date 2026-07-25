import { Radar, RadarChart as RechartsRadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer, Tooltip } from 'recharts';

interface Props {
  domainScores: Record<string, number>;
}

const DOMAIN_META: Record<string, { label: string; color: string }> = {
  'Web Security': { label: 'Web', color: '#0ca5eb' },
  'Network Security': { label: 'Network', color: '#00ff88' },
  'DFIR': { label: 'DFIR', color: '#a855f7' },
  'SOC/SIEM': { label: 'SOC', color: '#fb923c' },
  'Threat Hunting': { label: 'Hunting', color: '#f472b6' },
  'Malware/Reverse Engineering': { label: 'Malware', color: '#ef4444' },
};

export default function RadarChartComponent({ domainScores }: Props) {
  const data = Object.entries(domainScores).map(([domain, score]) => ({
    domain: DOMAIN_META[domain]?.label || domain,
    score: Math.round(score * 100),
    fullMark: 100,
    fill: DOMAIN_META[domain]?.color || '#0ca5eb',
  }));

  return (
    <div className="w-full h-[320px]">
      <ResponsiveContainer width="100%" height="100%">
        <RechartsRadarChart data={data} cx="50%" cy="50%" outerRadius="70%">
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
            formatter={(value: number) => [`${value}%`, 'Proficiency']}
          />
          <Radar
            name="Proficiency"
            dataKey="score"
            stroke="#0ca5eb"
            fill="#0ca5eb"
            fillOpacity={0.15}
            strokeWidth={2}
          />
        </RechartsRadarChart>
      </ResponsiveContainer>
    </div>
  );
}
