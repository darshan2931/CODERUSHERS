import {
  Radar,
  RadarChart as RechartsRadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
  Tooltip,
} from 'recharts'

interface RadarChartProps {
  domainScores: Record<string, number>
}

const DOMAIN_LABELS: Record<string, string> = {
  'Web Security': 'Web',
  'Network Security': 'Network',
  'DFIR': 'DFIR',
  'SOC/SIEM': 'SOC',
  'Threat Hunting': 'Hunting',
  'Malware/Reverse Engineering': 'Malware',
}

export default function RadarChart({ domainScores }: RadarChartProps) {
  const data = Object.entries(domainScores).map(([domain, score]) => ({
    domain: DOMAIN_LABELS[domain] || domain,
    score: Math.round(score * 100),
    fullMark: 100,
  }))

  return (
    <ResponsiveContainer width="100%" height={400}>
      <RechartsRadarChart cx="50%" cy="50%" outerRadius="70%" data={data}>
        <PolarGrid stroke="#374151" />
        <PolarAngleAxis
          dataKey="domain"
          tick={{ fill: '#9CA3AF', fontSize: 12 }}
        />
        <PolarRadiusAxis
          angle={30}
          domain={[0, 100]}
          tick={{ fill: '#6B7280', fontSize: 10 }}
        />
        <Radar
          name="Proficiency"
          dataKey="score"
          stroke="#0EA5E9"
          fill="#0EA5E9"
          fillOpacity={0.5}
        />
        <Tooltip
          contentStyle={{
            backgroundColor: '#1F2937',
            border: '1px solid #374151',
            borderRadius: '8px',
          }}
          itemStyle={{ color: '#F3F4F6' }}
        />
      </RechartsRadarChart>
    </ResponsiveContainer>
  )
}
