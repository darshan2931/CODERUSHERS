const API_BASE = ''

export interface Skill {
  skill_id: string
  name: string
  domain: string
  difficulty: string
  confidence: number
  matched_keywords: string[]
}

export interface Certification {
  id: string
  name: string
  full_name: string
  domains: string[]
  difficulty: string
}

export interface JobTitle {
  id: string
  title: string
  primary_domain: string
  secondary_domains: string[]
  experience_level: string
}

export interface CVParseResponse {
  user_id: string
  skills: Skill[]
  certifications: Certification[]
  job_titles: JobTitle[]
  domain_scores: Record<string, number>
}

export interface LearningPathResponse {
  user_id: string
  experience_level: string
  target_role: JobTitle | null
  total_hours: number
  path: {
    skip: string[]
    foundation: string[]
    primary_path: string[]
    stretch: string[]
  }
  domain_scores: Record<string, number>
}

let authToken: string | null = null

export async function getToken(): Promise<string> {
  if (authToken) return authToken

  const response = await fetch(`${API_BASE}/api/auth/token`, {
    method: 'POST',
  })
  const data = await response.json()
  authToken = data.access_token as string
  return authToken
}

export async function parseCV(file: File): Promise<CVParseResponse> {
  const token = await getToken()
  const formData = new FormData()
  formData.append('file', file)

  const response = await fetch(`${API_BASE}/api/parse-cv`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: formData,
  })

  if (!response.ok) {
    const error = await response.json()
    throw new Error(error.detail || 'Failed to parse CV')
  }

  return response.json()
}

export async function getLearnerPath(userId: string): Promise<LearningPathResponse> {
  const token = await getToken()

  const response = await fetch(`${API_BASE}/api/learner-path/${userId}`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  if (!response.ok) {
    const error = await response.json()
    throw new Error(error.detail || 'Failed to get learner path')
  }

  return response.json()
}
