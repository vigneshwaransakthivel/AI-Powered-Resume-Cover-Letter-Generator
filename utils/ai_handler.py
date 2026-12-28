"""
AI Handler module for Gemini API integration
"""

import google.generativeai as genai
import os
from typing import Optional


class AIHandler:
    def __init__(self, api_key: Optional[str] = None):
        """Initialize AI Handler with Gemini API"""
        if api_key:
            genai.configure(api_key=api_key)
        elif os.getenv("GEMINI_API_KEY"):
            genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        else:
            raise ValueError("GEMINI_API_KEY not provided")
        
        self.model = genai.GenerativeModel("gemini-pro")
    
    def generate_resume_summary(self, user_data: dict) -> str:
        """Generate professional resume summary"""
        prompt = f"""Generate a professional career summary (3-4 sentences) for a resume based on this information:
        
Name: {user_data.get('name', '')}
Target Job Role: {user_data.get('target_job_role', '')}
Experience: {user_data.get('experience', '')}
Key Skills: {', '.join(user_data.get('technical_skills', []))}

Important: Be concise, professional, and do NOT invent any qualifications or experience.
Focus on the user's actual information provided above.
Make it relevant to the target job role."""

        response = self.model.generate_content(prompt)
        return response.text if response else ""
    
    def generate_resume_content(self, user_data: dict) -> dict:
        """Generate complete resume content"""
        prompt = f"""Generate professional resume content in JSON format based on this information:

Name: {user_data.get('name', '')}
Email: {user_data.get('email', '')}
Phone: {user_data.get('phone', '')}
Location: {user_data.get('location', '')}
Target Job Role: {user_data.get('target_job_role', '')}
Target Company: {user_data.get('target_company', '')}
Experience: {user_data.get('experience', '')}
Education: {user_data.get('education', '')}
Technical Skills: {', '.join(user_data.get('technical_skills', []))}
Soft Skills: {', '.join(user_data.get('soft_skills', []))}
Projects: {user_data.get('projects', '')}
Certifications: {user_data.get('certifications', '')}
Achievements: {user_data.get('achievements', '')}

IMPORTANT RULES:
1. Do NOT invent any qualifications, experience, or achievements
2. Only use information provided by the user
3. Improve grammar and sentence structure
4. Make content relevant to the target job role
5. Keep it professional and concise
6. Return ONLY valid JSON with no additional text

Return JSON with these exact fields:
{{
  "career_summary": "Professional summary",
  "experience": "Formatted experience section",
  "education": "Formatted education section",
  "skills": "Formatted skills section",
  "projects": "Formatted projects section",
  "certifications": "Formatted certifications section"
}}"""

        response = self.model.generate_content(prompt)
        
        # Parse the response
        try:
            import json
            # Extract JSON from response text
            text = response.text
            # Find JSON in the response
            start_idx = text.find('{')
            end_idx = text.rfind('}') + 1
            if start_idx != -1 and end_idx > start_idx:
                json_str = text[start_idx:end_idx]
                return json.loads(json_str)
        except:
            pass
        
        # Fallback structure
        return {
            "career_summary": response.text if response else "",
            "experience": user_data.get('experience', ''),
            "education": user_data.get('education', ''),
            "skills": f"{', '.join(user_data.get('technical_skills', []))} | {', '.join(user_data.get('soft_skills', []))}",
            "projects": user_data.get('projects', ''),
            "certifications": user_data.get('certifications', '')
        }
    
    def generate_cover_letter(self, user_data: dict) -> str:
        """Generate personalized cover letter"""
        prompt = f"""Generate a professional cover letter based on this information:

Name: {user_data.get('name', '')}
Email: {user_data.get('email', '')}
Phone: {user_data.get('phone', '')}
Location: {user_data.get('location', '')}
Target Job Role: {user_data.get('target_job_role', '')}
Target Company: {user_data.get('target_company', '')}
Experience: {user_data.get('experience', '')}
Key Skills: {', '.join(user_data.get('technical_skills', []))} | {', '.join(user_data.get('soft_skills', []))}
Projects: {user_data.get('projects', '')}
Education: {user_data.get('education', '')}

IMPORTANT RULES:
1. Do NOT invent any qualifications, experience, or projects
2. Use only information provided by the user
3. Format as a professional cover letter (3-4 paragraphs)
4. Include: greeting, introduction, body (highlighting relevant skills), and closing
5. Make it specific to the target company and job role
6. Maintain professional language and tone"""

        response = self.model.generate_content(prompt)
        return response.text if response else ""
    
    def suggest_skills(self, current_skills: list, target_job_role: str) -> dict:
        """Suggest additional skills based on target job role"""
        prompt = f"""Based on the target job role and current skills, suggest improvements:

Target Job Role: {target_job_role}
Current Skills: {', '.join(current_skills)}

Analyze and provide in JSON format:
{{
  "highly_recommended": ["skill1", "skill2", ...],
  "complementary": ["skill1", "skill2", ...],
  "learning_path": "Brief suggestion on learning sequence"
}}

Only suggest relevant skills. Return ONLY valid JSON."""

        response = self.model.generate_content(prompt)
        
        try:
            import json
            text = response.text
            start_idx = text.find('{')
            end_idx = text.rfind('}') + 1
            if start_idx != -1 and end_idx > start_idx:
                json_str = text[start_idx:end_idx]
                return json.loads(json_str)
        except:
            pass
        
        return {
            "highly_recommended": [],
            "complementary": [],
            "learning_path": "Consider learning new technologies relevant to your target role."
        }
    
    def improve_content(self, content: str, content_type: str = "general") -> str:
        """Improve content grammar and structure"""
        prompt = f"""Improve the following {content_type} content. 
Enhance grammar, clarity, and professionalism while maintaining the original meaning.
Do NOT add new information or qualifications.

Original content:
{content}

Return ONLY the improved content without explanations."""

        response = self.model.generate_content(prompt)
        return response.text if response else content
