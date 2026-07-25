const API_BASE = '';

async function apiFetch(path: string, options: RequestInit = {}) {
  const token = localStorage.getItem('pwndora_token');
  const headers: Record<string, string> = { ...(options.headers as Record<string, string> || {}) };
  if (token) headers['Authorization'] = `Bearer ${token}`;
  const response = await fetch(`${API_BASE}${path}`, { ...options, headers });
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Request failed' }));
    throw new Error(error.detail || 'Request failed');
  }
  return response.json();
}

export interface Skill {
  skill_id: string;
  name: string;
  domain: string;
  difficulty: string;
  confidence: number;
  matched_keywords: string[];
}

export interface Certification {
  id: string;
  name: string;
  full_name: string;
  domains: string[];
  difficulty: string;
}

export interface JobTitle {
  id: string;
  title: string;
  primary_domain: string;
  secondary_domains: string[];
  experience_level: string;
}

export interface CVParseResponse {
  user_id: string;
  skills: Skill[];
  certifications: Certification[];
  job_titles: JobTitle[];
  domain_scores: Record<string, number>;
}

export interface LearningPathResponse {
  user_id: string;
  experience_level: string;
  target_role: JobTitle | null;
  total_hours: number;
  path: {
    skip: string[];
    foundation: string[];
    primary_path: string[];
    stretch: string[];
  };
  path_progress: Record<string, string>;
  domain_scores: Record<string, number>;
}

export interface UserProfile {
  id: string;
  email: string;
  username: string;
  full_name: string | null;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user_id: string;
  username: string;
}

export async function register(email: string, username: string, password: string, full_name?: string): Promise<TokenResponse> {
  return apiFetch('/api/auth/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, username, password, full_name }),
  });
}

export async function loginApi(email: string, password: string): Promise<TokenResponse> {
  return apiFetch('/api/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  });
}

export async function getMe(token?: string): Promise<UserProfile> {
  return apiFetch('/api/auth/me', {
    headers: token ? { Authorization: `Bearer ${token}` } : {},
  });
}

export async function parseCV(file: File): Promise<CVParseResponse> {
  const formData = new FormData();
  formData.append('file', file);
  return apiFetch('/api/parse-cv', { method: 'POST', body: formData });
}

export async function getLearnerPath(): Promise<LearningPathResponse> {
  return apiFetch('/api/learner-path');
}

export interface AIMentorAdvice {
  text: string;
}

export async function getAIMentorAdvice(question: string): Promise<AIMentorAdvice> {
  return apiFetch('/api/ai-mentor/ask', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question }),
  });
}

export function logout() {
  localStorage.removeItem('pwndora_token');
}

export interface SkillDetails {
  id: string;
  name: string;
  domain: string;
  difficulty: string;
  prerequisites: string[];
  labs: string[];
  estimated_hours: number;
  keywords: string[];
}

export async function getSkillDetails(skillName: string): Promise<SkillDetails> {
  return apiFetch(`/api/skills/${encodeURIComponent(skillName)}`);
}

export async function toggleRoadmapStep(skillName: string): Promise<any> {
  return apiFetch(`/api/roadmap/toggle/${encodeURIComponent(skillName)}`, { method: 'POST' });
}
