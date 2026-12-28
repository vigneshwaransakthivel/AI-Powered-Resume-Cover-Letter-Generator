"""
AI Handler module for Groq API integration
Provides reusable interface for text generation tasks
"""

from groq import Groq
import os
from typing import Optional


class AIHandler:
    """
    Handler for Groq API communication
    
    Supports:
    - Llama 3.3 70B Versatile (recommended for complex tasks)
    - Llama 3.1 8B Instant (faster, good for simple tasks)
    - OpenAI GPT OSS models (high quality)
    """
    
    # Available models
    MODEL_VERSATILE = "llama-3.3-70b-versatile"  # Production model
    MODEL_INSTANT = "llama-3.1-8b-instant"      # Fast production model
    MODEL_GPT_OSS_120B = "openai/gpt-oss-120b"  # Slower but higher quality
    MODEL_GPT_OSS_20B = "openai/gpt-oss-20b"    # Good balance
    
    def __init__(self, api_key: Optional[str] = None, model: str = MODEL_VERSATILE):
        """
        Initialize AI Handler with Groq API
        
        Args:
            api_key: Groq API key (uses GROQ_API_KEY env var if not provided)
            model: Model to use (default: llama-3.3-70b-versatile)
        
        Raises:
            ValueError: If API key is not provided and env var not set
        """
        api_key = api_key or os.getenv("GROQ_API_KEY")
        
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found. Please provide an API key or set "
                "the GROQ_API_KEY environment variable."
            )
        
        self.client = Groq(api_key=api_key)
        self.model = model
    
    def _send_prompt(self, prompt: str, system_prompt: Optional[str] = None) -> Optional[str]:
        """
        Send a prompt to Groq and get response
        
        Args:
            prompt: The user prompt
            system_prompt: Optional system context/instructions
        
        Returns:
            Generated text or None if request fails
        
        Raises:
            RuntimeError: For network errors, API failures, rate limits
        """
        try:
            messages = []
            
            if system_prompt:
                messages.append({
                    "role": "system",
                    "content": system_prompt
                })
            
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=2000
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            # Provide detailed error information
            error_msg = str(e)
            
            if "401" in error_msg or "authentication" in error_msg.lower():
                raise RuntimeError(
                    "Authentication failed. Please check your GROQ_API_KEY. "
                    "Make sure it is valid and not expired."
                )
            elif "429" in error_msg or "rate" in error_msg.lower():
                raise RuntimeError(
                    "Rate limit exceeded. Please wait a moment and try again."
                )
            elif "timeout" in error_msg.lower():
                raise RuntimeError(
                    "Request timed out. The API server may be temporarily unavailable. "
                    "Please try again."
                )
            else:
                raise RuntimeError(
                    f"API request failed: {error_msg}"
                )
    
    def generate_resume_summary(self, user_data: dict) -> str:
        """
        Generate professional resume summary using Groq
        
        Args:
            user_data: Dictionary containing user information
        
        Returns:
            Professional summary (3-4 sentences)
        """
        prompt = f"""Generate a professional career summary (3-4 sentences) for a resume based on this information:
        
Name: {user_data.get('name', '')}
Target Job Role: {user_data.get('target_job_role', '')}
Experience: {user_data.get('experience', '')}
Key Skills: {', '.join(user_data.get('technical_skills', []))}

Important: Be concise, professional, and do NOT invent any qualifications or experience.
Focus on the user's actual information provided above.
Make it relevant to the target job role."""

        try:
            response = self._send_prompt(prompt)
            return response if response else ""
        except RuntimeError as e:
            raise e
    
    def generate_resume_content(self, user_data: dict) -> dict:
        """
        Generate complete resume content using Groq
        
        Args:
            user_data: Dictionary containing all user information
        
        Returns:
            Dictionary with formatted resume sections
        """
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

        try:
            response = self._send_prompt(prompt)
            
            # Parse the response
            if response:
                import json
                # Extract JSON from response text
                text = response
                # Find JSON in the response
                start_idx = text.find('{')
                end_idx = text.rfind('}') + 1
                if start_idx != -1 and end_idx > start_idx:
                    json_str = text[start_idx:end_idx]
                    return json.loads(json_str)
        except RuntimeError as e:
            raise e
        except Exception:
            pass
        
        # Fallback structure
        return {
            "career_summary": "",
            "experience": user_data.get('experience', ''),
            "education": user_data.get('education', ''),
            "skills": f"{', '.join(user_data.get('technical_skills', []))} | {', '.join(user_data.get('soft_skills', []))}",
            "projects": user_data.get('projects', ''),
            "certifications": user_data.get('certifications', '')
        }
    
    def generate_cover_letter(self, user_data: dict) -> str:
        """
        Generate personalized cover letter using Groq
        
        Args:
            user_data: Dictionary containing user information
        
        Returns:
            Professional cover letter (3-4 paragraphs)
        """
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

        try:
            response = self._send_prompt(prompt)
            return response if response else ""
        except RuntimeError as e:
            raise e
    
    def suggest_skills(self, current_skills: list, target_job_role: str) -> dict:
        """
        Suggest additional skills based on target job role using Groq
        
        Args:
            current_skills: List of skills user currently has
            target_job_role: Desired job role
        
        Returns:
            Dictionary with skill recommendations
        """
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

        try:
            response = self._send_prompt(prompt)
            
            if response:
                import json
                text = response
                start_idx = text.find('{')
                end_idx = text.rfind('}') + 1
                if start_idx != -1 and end_idx > start_idx:
                    json_str = text[start_idx:end_idx]
                    return json.loads(json_str)
        except RuntimeError as e:
            raise e
        except Exception:
            pass
        
        return {
            "highly_recommended": [],
            "complementary": [],
            "learning_path": "Consider learning new technologies relevant to your target role."
        }
    
    def improve_content(self, content: str, content_type: str = "general") -> str:
        """
        Improve content grammar and structure using Groq
        
        Args:
            content: Text to improve
            content_type: Type of content (resume, cover_letter, etc)
        
        Returns:
            Improved content with better grammar and clarity
        """
        prompt = f"""Improve the following {content_type} content. 
Enhance grammar, clarity, and professionalism while maintaining the original meaning.
Do NOT add new information or qualifications.

Original content:
{content}

Return ONLY the improved content without explanations."""

        try:
            response = self._send_prompt(prompt)
            return response if response else content
        except RuntimeError as e:
            raise e
