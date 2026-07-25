"""AI Mentor service for personalized learning guidance."""
import json
import os
from typing import Dict, List, Any, Optional

# Optional LLM imports - Only Mistral and Gemini
try:
    import mistralai
    MISTRAL_AVAILABLE = True
except ImportError:
    MISTRAL_AVAILABLE = False

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False


class AIMentor:
    def __init__(self, taxonomy: dict, learner_profile: Optional[dict] = None):
        self.taxonomy = taxonomy
        self.learner_profile = learner_profile or {}
        self._init_resources()
        self._init_llm()

    def _init_llm(self):
        """Initialize LLM clients if API keys are available.
        Priority: Mistral (primary) -> Gemini (fallback)
        """
        self.llm_client = None
        self.llm_provider = None
        
        # Primary: Mistral AI
        mistral_key = os.getenv("MISTRAL_API_KEY")
        if mistral_key and MISTRAL_AVAILABLE:
            self.llm_client = mistralai.Mistral(api_key=mistral_key)
            self.llm_provider = "mistral"
        # Fallback: Google Gemini
        elif os.getenv("GEMINI_API_KEY") and GEMINI_AVAILABLE:
            genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
            self.llm_client = genai.GenerativeModel('gemini-1.5-pro')
            self.llm_provider = "gemini"
        else:
            self.llm_client = None
            self.llm_provider = None

    def _init_resources(self):
        self.resources = [
            {
                "type": "video",
                "title": "Introduction to Network Security",
                "url": "https://www.youtube.com/watch?v=1234567890",
                "difficulty": "beginner",
                "estimated_time_hours": 3,
                "platform": "YouTube",
                "skills": ["Network Security"],
                "domain": "Network Security"
            },
            {
                "type": "article",
                "title": "OWASP Top 10 Web Application Security Risks",
                "url": "https://owasp.org/www-project-top-ten/",
                "difficulty": "intermediate",
                "estimated_time_hours": 2,
                "platform": "OWASP",
                "skills": ["Web Security", "OWASP Top 10"],
                "domain": "Web Security"
            },
            {
                "type": "project",
                "title": "Home Security Lab Setup",
                "url": "https://www.pcmag.com/how-to/how-to-build-a-home-lab",
                "difficulty": "intermediate",
                "estimated_time_hours": 8,
                "platform": "DIY",
                "skills": ["Hardware Setup", "Network Security"],
                "domain": "Network Security"
            },
            {
                "type": "course",
                "title": "CompTIA Security+ Certification Study Guide",
                "url": "https://www.comptia.org/certifications/security",
                "difficulty": "intermediate",
                "estimated_time_hours": 40,
                "platform": "CompTIA",
                "skills": ["All Domains"],
                "domain": "All Domains"
            },
            {
                "type": "tool",
                "title": "Wireshark Network Analyzer",
                "url": "https://www.wireshark.org/",
                "difficulty": "beginner",
                "estimated_time_hours": 1,
                "platform": "Free Software",
                "skills": ["Network Traffic Analysis"],
                "domain": "Network Security"
            },
            {
                "type": "video",
                "title": "Malware Analysis Fundamentals",
                "url": "https://www.youtube.com/watch?v=5678901234",
                "difficulty": "advanced",
                "estimated_time_hours": 6,
                "platform": "YouTube",
                "skills": ["Malware Analysis", "Reverse Engineering"],
                "domain": "Malware/Reverse Engineering"
            },
            {
                "type": "article",
                "title": "Cloud Security Best Practices",
                "url": "https://resources.checkpoint.com/cloud-security-best-practices",
                "difficulty": "intermediate",
                "estimated_time_hours": 3,
                "platform": "Check Point",
                "skills": ["Cloud Security", "AWS Security"],
                "domain": "Cloud Security"
            },
            {
                "type": "project",
                "title": "Docker Container Security Lab",
                "url": "https://github.com/darag7/ContainerSecurity",
                "difficulty": "intermediate",
                "estimated_time_hours": 10,
                "platform": "GitHub",
                "skills": ["Container Security", "Docker"],
                "domain": "Software Security"
            }
        ]

    def get_advice(self, question: str, context: dict = None) -> str:
        user_context = context or self.learner_profile
        
        # Try LLM first if available
        if self.llm_client:
            try:
                return self._get_llm_advice(question, user_context)
            except Exception as e:
                print(f"LLM error, falling back to rule-based: {e}")
        
        # Fallback to rule-based
        advice = self._generate_advice(question, user_context)
        return self._format_advice(advice, user_context)

    def _generate_advice(self, question: str, user_context: dict) -> dict:
        question_lower = question.lower()
        skills = self._get_skills_from_context(user_context)
        experience_level = user_context.get("experience_level", "beginner")

        if "network" in question_lower:
            return self._get_network_advice(skills, experience_level)
        elif "security" in question_lower and "web" in question_lower:
            return self._get_web_advice(skills, experience_level)
        elif "python" in question_lower:
            return self._get_python_advice(skills, experience_level)
        elif "cloud" in question_lower:
            return self._get_cloud_advice(skills, experience_level)
        elif "malware" in question_lower or "virus" in question_lower:
            return self._get_malware_advice(skills, experience_level)
        elif "security" in question_lower:
            return self._get_general_security_advice(skills, experience_level)
        else:
            return self._get_default_advice(question, skills, experience_level)

    def _get_llm_advice(self, question: str, user_context: dict) -> str:
        """Get advice from LLM with user context."""
        # Build context for LLM
        skills = self._get_skills_from_context(user_context)
        skill_names = [s.get("name", "") for s in skills[:10]]
        experience_level = user_context.get("experience_level", "beginner")
        target_role = user_context.get("target_role", {})
        target_role_title = target_role.get("title", "Not specified") if target_role else "Not specified"
        
        system_prompt = f"""You are an expert cybersecurity career mentor. Provide personalized, actionable learning guidance.

User Profile:
- Experience Level: {experience_level}
- Target Role: {target_role_title}
- Current Skills: {', '.join(skill_names) if skill_names else 'None identified'}
- Available Domains: Network Security, Web Security, Cloud Security, DFIR, SOC/SIEM, Threat Hunting, Malware/Reverse Engineering, Software Security

Guidelines:
1. Be specific and actionable
2. Reference free resources when possible (YouTube, docs, GitHub)
3. Suggest concrete next steps, projects, and certifications
4. Match advice to user's experience level
5. Keep response concise but comprehensive

Format response as:
## 🎓 Personalized Learning Advice

Based on your current profile:
- Experience Level: {experience_level}
- Target Role: {target_role_title}
- Skills Identified: {len(skill_names)}

## 🚀 Next Steps:
1. [specific step]
2. [specific step]
3. [specific step]

## 📚 Recommended Resources:
• **Title** (type) - X hours - URL

## 💼 Suggested Projects:
• Project 1
• Project 2

## 🏆 Certification Path:
• Cert 1
• Cert 2

💡 Next Action: Let me know what you want to explore next!"""

        user_prompt = f"Question: {question}\n\nPlease provide personalized cybersecurity learning guidance based on my profile above."

        try:
            if self.llm_provider == "gemini":
                response = self.llm_client.generate_content(
                    f"{system_prompt}\n\n{user_prompt}",
                    generation_config=genai.GenerationConfig(
                        temperature=0.7,
                        max_output_tokens=1500,
                    )
                )
                return response.text
            elif self.llm_provider == "mistral":
                response = self.llm_client.chat.complete(
                    model="mistral-small-latest",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7,
                    max_tokens=1500
                )
                return response.choices[0].message.content
        except Exception as e:
            raise e
        
        # Fallback to rule-based
        advice = self._generate_advice(question, {**user_context, "skills": json.dumps([s for s in skills])})
        return self._format_advice(advice, {**user_context, "skills": json.dumps([s for s in skills])})

    def _get_skills_from_context(self, context: dict) -> List[dict]:
        skills_val = context.get("skills", [])
        if isinstance(skills_val, list):
            return skills_val
        if isinstance(skills_val, str):
            try:
                return json.loads(skills_val)
            except Exception:
                return []
        return []

    def _get_network_advice(self, skills: List[dict], experience_level: str) -> dict:
        learned_network_skills = [s for s in skills if "Network Security" in s.get("domain", "")]
        has_wireshark = any("wireshark" in s.get("name", "").lower() for s in learned_network_skills)

        if experience_level == "beginner":
            if not has_wireshark:
                return {
                    "next_steps": [
                        "Learn Wireshark network traffic analysis",
                        "Setup home lab with virtual machines",
                        "Practice packet capture and analysis"
                    ],
                    "resources": [
                        {
                            "title": "Wireshark Official Tutorials",
                            "url": "https://www.wireshark.org/playbooks",
                            "type": "article",
                            "estimated_time_hours": 2
                        },
                        {
                            "title": "Home Lab Setup Guide",
                            "url": "https://www.pcmag.com/how-to/how-to-build-a-home-lab",
                            "type": "article",
                            "estimated_time_hours": 5
                        }
                    ],
                    "project_ideas": [
                        "Analyze network traffic from PCAP files",
                        "Setup a basic firewall rule lab",
                        "Practice packet sniffing in a virtual environment"
                    ],
                    "certifications": ["CompTIA Network+", "Cisco CCNA"]
                }
            else:
                return {
                    "next_steps": [
                        "Advance to IDS/IPS configuration",
                        "Learn threat hunting with network data",
                        "Practice log analysis from network devices"
                    ],
                    "resources": [
                        {
                            "title": "Snort IDS/IPS Configuration",
                            "url": "https://docs.snort.org/",
                            "type": "article",
                            "estimated_time_hours": 3
                        },
                        {
                            "title": "Network Forensics",
                            "url": "https://www.sans.org/digitalpubs/library/network-forensics",
                            "type": "course",
                            "estimated_time_hours": 8
                        }
                    ],
                    "project_ideas": [
                        "Build a simple IDS for a virtual network",
                        "Analyze malicious network traffic",
                        "Create network monitoring dashboards"
                    ],
                    "certifications": ["GIAC Net Warfare Analyst (GWAPT)"]
                }
        elif experience_level == "intermediate":
            return {
                "next_steps": [
                    "Learn advanced threat hunting techniques",
                    "Study SIEM implementation and log analysis",
                    "Practice malware traffic analysis"
                ],
                "resources": [
                    {
                        "title": "SIEM Implementation Guide",
                        "url": "https://docs.splunk.com/Documentation",
                        "type": "article",
                        "estimated_time_hours": 2
                    },
                    {
                        "title": "Advanced Network Security",
                        "url": "https://www.linux.com/topic/network-security",
                        "type": "course",
                        "estimated_time_hours": 10
                    }
                ],
                "project_ideas": [
                    "Build a security operations center dashboard",
                    "Implement automated log correlation",
                    "Create network traffic baselines"
                ],
                "certifications": ["GIAC Security Operations Analyst (GCSSA)"]
            }

        else:
            return {
                "next_steps": [
                    "Master advanced penetration testing",
                    "Lead security architecture design",
                    "Train junior security analysts"
                ],
                "resources": [
                    {
                        "title": "Advanced Penetration Testing",
                        "url": "https://www.pentestpartners.com/",
                        "type": "course",
                        "estimated_time_hours": 20
                    },
                    {
                        "title": "Security Architecture",
                        "url": "https://resources.checkpoint.com/security-architecture",
                        "type": "article",
                        "estimated_time_hours": 3
                    }
                ],
                "project_ideas": [
                    "Design and implement enterprise security architecture",
                    "Mentoring junior security team",
                    "Incident response planning and execution"
                ],
                "certifications": ["CISSP", "Plus GIAC certifications"]
            }

    def _get_web_advice(self, skills: List[dict], experience_level: str) -> dict:
        learned_web_skills = [s for s in skills if "Web Security" in s.get("domain", "")]

        if experience_level == "beginner":
            if not learned_web_skills:
                return {
                    "next_steps": [
                        "Learn OWASP Top 10 vulnerabilities",
                        "Practice XSS, SQL injection prevention",
                        "Setup web application testing lab"
                    ],
                    "resources": [
                        {
                            "title": "OWASP Top 10 2021",
                            "url": "https://owasp.org/www-project-top-ten/",
                            "type": "article",
                            "estimated_time_hours": 2
                        },
                        {
                            "title": "Web Security Testing with OWASP ZAP",
                            "url": "https://owasp.org/www-tool-zap/",
                            "type": "tool",
                            "estimated_time_hours": 1
                        }
                    ],
                    "project_ideas": [
                        "Test local web applications for security flaws",
                        "Create security scanning reports",
                        "Practice secure coding techniques"
                    ],
                    "certifications": ["AWS Security Specialty"]
                }

        return {
            "next_steps": [
                "Learn advanced web application testing",
                "Study API security and testing",
                "Practice business logic vulnerability testing"
            ],
            "resources": [
                {
                    "title": "API Security Testing",
                    "url": "https://apisec.ai/",
                    "type": "course",
                    "estimated_time_hours": 8
                },
                {
                    "title": "Advanced XSS Techniques",
                    "url": "https://www.zdnet.com/security/security/",
                    "type": "article",
                    "estimated_time_hours": 2
                }
            ],
            "project_ideas": [
                "Test RESTful API security",
                "Analyze web application architectures",
                "Create automated vulnerability scanners"
            ],
            "certifications": ["Offensive Security Web Expert (OSWE)"]
        }

    def _get_python_advice(self, skills: List[dict], experience_level: str) -> dict:
        learned_python_skills = [s for s in skills if s.get("name", "").lower() in ["python", "bash scripting", "sql"]]

        if not learned_python_skills:
            return {
                "next_steps": [
                    "Learn Python fundamentals for security",
                    "Practice penetration testing scripts",
                    "Master API automation and web scraping"
                ],
                "resources": [
                    {
                        "title": "Python for Security Professionals",
                        "url": "https://www.coursera.org/learn/python-security",
                        "type": "course",
                        "estimated_time_hours": 15
                    },
                    {
                        "title": "Shell Scripting for Beginners",
                        "url": "https://linuxconfig.org/shell-scripting-tutorial-for-beginners",
                        "type": "article",
                        "estimated_time_hours": 3
                    }
                ],
                "project_ideas": [
                    "Build port scanner scripts",
                    "Create automated vulnerability assessors",
                    "Develop log analysis tools"
                ],
                "certifications": ["Cisco CCNA Security"]
            }

        return {
            "next_steps": [
                "Learn security automation and scripting",
                "Master network reconnaissance tools",
                "Practice threat intelligence automation"
            ],
            "resources": [
                {
                    "title": "Penetration Testing Automation",
                    "url": "https://spaces.w3schools.com/",
                    "type": "article",
                    "estimated_time_hours": 5
                },
                {
                    "title": "Python Security Libraries",
                    "url": "https://pysecurity.info/",
                    "type": "course",
                    "estimated_time_hours": 10
                }
            ],
            "project_ideas": [
                "Build security tools and scripts",
                "Automate vulnerability assessments",
                "Create threat intelligence platforms"
            ],
            "certifications": ["GIAC Penetration Tester (GPEN)"]
        }

    def _get_cloud_advice(self, skills: List[dict], experience_level: str) -> dict:
        learned_cloud_skills = [s for s in skills if "AWS" in s.get("name", "") or "Cloud Security" in s.get("domain", "")]

        next_steps = [
            "Learn cloud security architecture",
            "Practice cloud compliance and governance",
            "Implement cloud security monitoring"
        ]
        resources = [
            {
                "title": "Cloud Security Alliance (CSA) Credits",
                "url": "https://cloudsecurityalliance.org/credits/",
                "type": "article",
                "estimated_time_hours": 3
            }
        ]

        if not learned_cloud_skills:
            next_steps.insert(0, "Start with cloud fundamentals and security basics")

        return {
            "next_steps": next_steps,
            "resources": resources,
            "project_ideas": [
                "Implement cloud security policies",
                "Practice cloud compliance audits",
                "Build cloud infrastructure security automation"
            ],
            "certifications": ["AWS Certified Security Specialty", "Microsoft Az-500"]
        }

    def _get_malware_advice(self, skills: List[dict], experience_level: str) -> dict:
        learned_malware_skills = [s for s in skills if "Malware" in s.get("name", "")]

        next_steps = [
            "Learn malware analysis techniques",
            "Practice reverse engineering",
            "Master threat intelligence and IOC analysis"
        ]
        resources = [
            {
                "title": "Malware Analysis for Beginners",
                "url": "https://www.owasp.org/www-project-malware-analysis/",
                "type": "article",
                "estimated_time_hours": 5
            }
        ]

        return {
            "next_steps": next_steps,
            "resources": resources,
            "project_ideas": [
                "Analyze malware samples and create detection rules",
                "Build sandbox environments for analysis",
                "Practice static and dynamic malware analysis"
            ],
            "certifications": ["Sans Malware Analysis (GREM)"]
        }

    def _get_general_security_advice(self, skills: List[dict], experience_level: str) -> dict:
        domain_scores = self.learner_profile.get("domain_scores", {})
        weakest_domain = min(domain_scores.items(), key=lambda x: x[1]) if domain_scores else None

        if weakest_domain and weakest_domain[1] < 0.2:
            return self._get_domain_specific_advice(weakest_domain[0], skills, experience_level)

        return {
            "next_steps": [
                "Focus on practical hands-on experience",
                "Join security communities and forums",
                "Work on real-world security projects"
            ],
            "resources": [
                {
                    "title": "Free Penetration Testing Tutorials",
                    "url": "https://www.hackthebox.com/",
                    "type": "platform",
                    "estimated_time_hours": 1
                },
                {
                    "title": "Security Blog Collection",
                    "url": "https://resources.checkpoint.com/",
                    "type": "article",
                    "estimated_time_hours": 2
                }
            ],
            "project_ideas": [
                "Contribute to open-source security projects",
                "Document security findings and best practices",
                "Share knowledge with online communities"
            ],
            "certifications": ["Various entry-level certifications"]
        }

    def _get_domain_specific_advice(self, domain: str, skills: List[dict], experience_level: str) -> dict:
        return {
            "next_steps": [
                f"Focus on strengthening {domain}",
                "Practice practical scenarios and labs",
                "Build portfolio projects in this area"
            ],
            "resources": [
                {
                    "title": f"Introduction to {domain}",
                    "url": f"https://www.tutorialspoint.com/{domain}",
                    "type": "tutorial",
                    "estimated_time_hours": 5
                }
            ],
            "project_ideas": [
                f"Create {domain} focused projects",
                f"Document learning journey in {domain}",
                f"Mentor others in {domain}"
            ],
            "certifications": [f"Relevant {domain} certifications"]
        }

    def _get_default_advice(self, question: str, skills: List[dict], experience_level: str) -> dict:
        return {
            "next_steps": [
                "Start by exploring your target roles",
                "Identify skill gaps based on your career goals",
                "Create a structured learning plan"
            ],
            "resources": [
                {
                    "title": "Career Path Planning",
                    "url": "https://www.careersample.com/career-planning",
                    "type": "article",
                    "estimated_time_hours": 2
                },
                {
                    "title": "Skills Assessment Tools",
                    "url": "https://www.skillsyouneed.com/",
                    "type": "assessment",
                    "estimated_time_hours": 1
                }
            ],
            "project_ideas": [
                "Develop a portfolio of security projects",
                "Create a personal learning dashboard",
                "Network with other cybersecurity professionals"
            ],
            "certifications": ["Start with foundational certifications"]
        }

    def _format_advice(self, advice: dict, user_context: dict) -> str:
        formatted = "## 🎓 Personalized Learning Advice\n\n"

        formatted += "Based on your current profile:\n"
        formatted += f"- Experience Level: {user_context.get('experience_level', 'beginner').title()}\n"
        formatted += f"- Target Role: {user_context.get('target_role', {}).get('title', 'Not specified')}\n"

        skills = self._get_skills_from_context(user_context)
        skill_count = len(skills)
        formatted += f"- Skills Identified: {skill_count}\n\n"

        formatted += f"## 🚀 Next Steps:\n"
        for i, step in enumerate(advice.get("next_steps", []), 1):
            formatted += f"{i}. {step}\n"
        formatted += "\n"

        resources = advice.get("resources", [])
        if resources:
            formatted += "## 📚 Recommended Resources:\n"
            for resource in resources[:3]:
                formatted += f"• **{resource['title']}** ({resource['type']})\n"
                formatted += f"  - Time: {resource.get('estimated_time_hours', 1)} hours\n"
                formatted += f"  - Link: {resource['url']}\n\n"

        formatted += "## 💼 Suggested Projects:\n"
        for project in advice.get("project_ideas", [])[:2]:
            formatted += f"• {project}\n"
        formatted += "\n"

        certifications = advice.get("certifications", [])
        if certifications:
            formatted += "## 🏆 Certification Path:\n"
            for cert in certifications[:2]:
                formatted += f"• {cert}\n"

        formatted += "\n💡 **Next Action:** Let me know what you want to learn next or if you need specific project guidance!**\n"
        return formatted