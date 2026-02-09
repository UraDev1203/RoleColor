"""
RoleColor Keyword Framework

This module defines keyword mappings for each RoleColor trait.
Supports both fixed keyword groups and dynamic extraction from OpenAI.
"""

import os
import json
from typing import Dict, Optional

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# Fixed keyword groups (fallback)
ROLE_COLOR_KEYWORDS = {
    "Builder": [
        # Innovation and vision
        "innovation", "innovative", "vision", "strategic", "strategy", "architect",
        "architecture", "design", "designing", "blueprint", "foundation", "framework",
        "pioneer", "pioneering", "create", "created", "creation", "build", "built",
        "building", "develop", "developed", "development", "establish", "established",
        # Leadership and initiative
        "lead", "led", "leading", "initiate", "initiated", "founder", "founded",
        "launch", "launched", "conceive", "conceived", "conceptualize", "conceptualized",
        # Technical depth
        "system", "systems", "platform", "platforms", "infrastructure", "scalable",
        "scalability", "optimize", "optimized", "optimization", "engineer", "engineering"
    ],
    
    "Thriver": [
        # Performance under pressure
        "fast-paced", "fast paced", "deadline", "deadlines", "pressure", "high-pressure",
        "high pressure", "urgent", "urgency", "critical", "time-sensitive", "time sensitive",
        "tight deadline", "tight deadlines", "deliver", "delivered", "delivery",
        # Ownership and accountability
        "ownership", "own", "owned", "accountable", "accountability", "responsible",
        "responsibility", "drive", "drove", "driving", "execute", "executed", "execution",
        # Results and impact
        "results", "result", "impact", "outcome", "outcomes", "achieve", "achieved",
        "achievement", "exceed", "exceeded", "surpass", "surpassed", "improve", "improved",
        "improvement", "increase", "increased", "reduce", "reduced", "optimize", "optimized"
    ],
    
    "Enabler": [
        # Collaboration and communication
        "collaborate", "collaborated", "collaboration", "collaborative", "team", "teams",
        "cross-functional", "cross functional", "coordinate", "coordinated",
        "coordination", "communicate", "communicated", "communication", "partner",
        "partnered", "partnership", "stakeholder", "stakeholders", "bridge", "bridged",
        # Facilitation and support
        "facilitate", "facilitated", "facilitation", "enable", "enabled", "support",
        "supported", "supporting", "assist", "assisted", "assistance", "help", "helped",
        "mentor", "mentored", "mentoring", "guide", "guided", "guiding",
        # Integration and connection
        "integrate", "integrated", "integration", "connect", "connected", "connection",
        "align", "aligned", "alignment", "unify", "unified", "synchronize", "synchronized"
    ],
    
    "Supportee": [
        # Reliability and consistency
        "reliable", "reliability", "consistent", "consistency", "stable", "stability",
        "maintain", "maintained", "maintenance", "sustain", "sustained", "sustainable",
        "steady", "dependable", "dependability", "robust", "robustness",
        # Quality and standards
        "quality", "standard", "standards", "best practices", "best practice",
        "compliance", "compliant", "documentation", "document", "documented",
        "test", "tested", "testing", "qa", "quality assurance", "verify", "verified",
        "validation", "validate", "validated", "monitor", "monitored", "monitoring",
        # Process and organization
        "process", "processes", "procedure", "procedures", "systematic", "methodical",
        "organized", "organization", "structure", "structured", "framework", "frameworks"
    ]
}


def extract_keywords_from_openai(resume_text: str) -> Optional[Dict[str, list]]:
    """
    Extract RoleColor keywords from resume using OpenAI.
    
    Args:
        resume_text: Full resume text
    
    Returns:
        Dictionary mapping RoleColor names to keyword lists, or None if API fails
    """
    try:
        from openai import OpenAI
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return None
        
        client = OpenAI(api_key=api_key)
        
        prompt = f"""Analyze the following resume and extract keywords/phrases that indicate each RoleColor trait.

RoleColor Definitions:
- Builder: Innovation, vision, strategy, architecture, long-term thinking, creating new systems, design, develop, build
- Thriver: Performance under pressure, ownership, results-driven, deadlines, adaptability, deliver, execute, achieve
- Enabler: Collaboration, communication, cross-functional coordination, team facilitation, partner, coordinate, bridge
- Supportee: Reliability, consistency, quality assurance, maintenance, systematic processes, test, document, maintain

Resume Text:
{resume_text[:3000]}

Instructions:
1. Extract 15-25 keywords, phrases, or terms for each RoleColor that appear in this specific resume
2. Prefer single words or short phrases (2-3 words max) that can be easily matched in text
3. Include variations (e.g., "collaborate", "collaborated", "collaboration")
4. Focus on words/phrases that are actually present in the resume text
5. Extract both explicit terms and implicit indicators of each trait

Return your response as a JSON object with this exact structure:
{{
    "Builder": ["keyword1", "keyword2", "phrase1", ...],
    "Thriver": ["keyword1", "keyword2", "phrase1", ...],
    "Enabler": ["keyword1", "keyword2", "phrase1", ...],
    "Supportee": ["keyword1", "keyword2", "phrase1", ...]
}}

Return only valid JSON, no additional text."""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert at analyzing resumes and extracting relevant keywords. Always return valid JSON."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000,
            temperature=0.3
        )
        
        response_text = response.choices[0].message.content.strip()
        
        # Try to parse JSON response
        # Sometimes the response might have markdown code blocks
        if response_text.startswith("```"):
            # Remove markdown code blocks
            lines = response_text.split("\n")
            response_text = "\n".join([line for line in lines if not line.strip().startswith("```")])
        
        keywords_dict = json.loads(response_text)
        
        # Validate structure
        expected_roles = ["Builder", "Thriver", "Enabler", "Supportee"]
        if all(role in keywords_dict for role in expected_roles):
            # Ensure all values are lists
            return {
                role: keywords_dict[role] if isinstance(keywords_dict[role], list) else []
                for role in expected_roles
            }
        
        return None
    
    except ImportError:
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing OpenAI response as JSON: {e}")
        return None
    except Exception as e:
        print(f"OpenAI API error during keyword extraction: {e}")
        return None


def get_keywords_for_role(role_color: str, dynamic_keywords: Optional[Dict[str, list]] = None) -> list:
    """
    Get keywords for a specific RoleColor.
    
    Args:
        role_color: One of "Builder", "Thriver", "Enabler", "Supportee"
        dynamic_keywords: Optional dictionary of dynamically extracted keywords
    
    Returns:
        List of keywords for the specified RoleColor
    """
    if dynamic_keywords and role_color in dynamic_keywords:
        return dynamic_keywords[role_color]
    return ROLE_COLOR_KEYWORDS.get(role_color, [])


def get_all_keywords(dynamic_keywords: Optional[Dict[str, list]] = None) -> Dict[str, list]:
    """
    Get all keyword mappings.
    
    Args:
        dynamic_keywords: Optional dictionary of dynamically extracted keywords
    
    Returns:
        Dictionary mapping RoleColor names to keyword lists
    """
    if dynamic_keywords:
        return dynamic_keywords.copy()
    return ROLE_COLOR_KEYWORDS.copy()
