"""
Resume Summary Rewriter Module

This module rewrites resume summaries to align with the dominant RoleColor.
"""

from typing import Optional
import os
import re

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv not installed, will use system env vars


# Template-based approach for resume rewriting
ROLE_COLOR_TEMPLATES = {
    "Builder": {
        "intro": "Strategic {role} with a strong focus on {focus_areas}.",
        "strength": "Proven ability to {builder_actions} that support growth and innovation.",
        "approach": "Driven by vision and long-term thinking, with expertise in {technical_areas}."
    },
    "Thriver": {
        "intro": "Results-driven {role} with a track record of {thriver_actions}.",
        "strength": "Thrives in fast-paced environments, consistently {performance_verbs} under pressure.",
        "approach": "Known for taking ownership and delivering measurable impact in {context_areas}."
    },
    "Enabler": {
        "intro": "Collaborative {role} specializing in {enabler_areas}.",
        "strength": "Skilled at {enabler_actions} and building strong cross-functional partnerships.",
        "approach": "Focuses on connecting teams and enabling seamless collaboration across {context_areas}."
    },
    "Supportee": {
        "intro": "Reliable {role} with expertise in {supportee_areas}.",
        "strength": "Committed to maintaining high standards of {quality_aspects} and consistency.",
        "approach": "Ensures stability and quality through systematic {process_verbs} and best practices."
    }
}


def extract_role_from_summary(summary: str) -> str:
    """
    Extract job role/title from summary (simple heuristic).
    
    Args:
        summary: Original resume summary
    
    Returns:
        Extracted role or generic "professional"
    """
    # Common role patterns
    role_patterns = [
        r'(?:software|backend|frontend|full.?stack|data|ml|ai|devops|product|project)\s+(?:engineer|developer|architect|manager|analyst|scientist)',
        r'(?:engineer|developer|architect|manager|analyst|scientist|designer|consultant)',
        r'(?:engineer|developer|professional)'
    ]
    
    summary_lower = summary.lower()
    for pattern in role_patterns:
        match = re.search(pattern, summary_lower)
        if match:
            return match.group(0).title()
    
    return "professional"


def rewrite_summary_template(summary: str, dominant_rolecolor: str) -> str:
    """
    Rewrite resume summary using templates (fallback method).
    
    Args:
        summary: Original resume summary
        dominant_rolecolor: Dominant RoleColor trait
    
    Returns:
        Rewritten summary aligned to the RoleColor
    """
    role = extract_role_from_summary(summary)
    templates = ROLE_COLOR_TEMPLATES.get(dominant_rolecolor, ROLE_COLOR_TEMPLATES["Builder"])
    
    # Simple extraction of key terms from original summary
    stop_words = {'with', 'and', 'the', 'that', 'this', 'from', 'have', 'been', 'years', 'experience', 
                  'worked', 'strong', 'focus', 'code', 'quality', 'testing', 'documentation', 'summary'}
    words = summary.lower().split()
    # Extract meaningful technical terms (longer words, not stop words)
    tech_terms = [w.strip('.,;:!?') for w in words 
                  if len(w.strip('.,;:!?')) > 5 and w.strip('.,;:!?') not in stop_words][:3]
    
    if dominant_rolecolor == "Builder":
        focus_areas = "system architecture and scalable solutions" if not tech_terms else ", ".join(tech_terms)
        return f"{templates['intro'].format(role=role, focus_areas=focus_areas)} {templates['strength'].format(builder_actions='design solutions')} {templates['approach'].format(technical_areas=focus_areas)}"
    
    elif dominant_rolecolor == "Thriver":
        return f"{templates['intro'].format(role=role, thriver_actions='exceeding expectations')} {templates['strength'].format(performance_verbs='delivering results')} {templates['approach'].format(context_areas='challenging projects')}"
    
    elif dominant_rolecolor == "Enabler":
        return f"{templates['intro'].format(role=role, enabler_areas='team collaboration and coordination')} {templates['strength'].format(enabler_actions='facilitating communication')} {templates['approach'].format(context_areas='diverse teams')}"
    
    else:  # Supportee
        return f"{templates['intro'].format(role=role, supportee_areas='quality assurance and maintenance')} {templates['strength'].format(quality_aspects='reliability and performance')} {templates['approach'].format(process_verbs='processes')}"


def rewrite_summary_llm(summary: str, dominant_rolecolor: str, scores: dict) -> Optional[str]:
    """
    Rewrite resume summary using an LLM API (OpenAI).
    
    Args:
        summary: Original resume summary
        dominant_rolecolor: Dominant RoleColor trait
        scores: Full score distribution for context
    
    Returns:
        Rewritten summary or None if API call fails
    """
    try:
        from openai import OpenAI
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return None
        
        client = OpenAI(api_key=api_key)
        
        prompt = f"""Rewrite the following resume summary to emphasize {dominant_rolecolor} traits while keeping it authentic and professional.

RoleColor Context:
- {dominant_rolecolor}: {scores[dominant_rolecolor]:.2%}
- The summary should highlight {dominant_rolecolor} characteristics naturally

Original Summary:
{summary}

Requirements:
- 4-6 lines
- Professional tone
- Keep original experience and skills
- Emphasize {dominant_rolecolor} traits: {get_rolecolor_description(dominant_rolecolor)}
- Do NOT include section headers like "SUMMARY" or "PROFILE"
- Write only the summary text itself

Rewritten Summary:"""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional resume writer specializing in highlighting team contribution styles."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    
    except ImportError:
        return None
    except Exception as e:
        print(f"LLM API error: {e}")
        return None


def get_rolecolor_description(rolecolor: str) -> str:
    """Get description of RoleColor traits."""
    descriptions = {
        "Builder": "innovation, vision, strategy, architecture, and long-term thinking",
        "Thriver": "performance under pressure, ownership, results-driven approach, and adaptability",
        "Enabler": "collaboration, communication, cross-functional coordination, and team facilitation",
        "Supportee": "reliability, consistency, quality assurance, and systematic processes"
    }
    return descriptions.get(rolecolor, "")


def rewrite_summary(summary: str, dominant_rolecolor: str, scores: dict, use_llm: bool = False) -> str:
    """
    Rewrite resume summary to align with dominant RoleColor.
    
    Args:
        summary: Original resume summary
        dominant_rolecolor: Dominant RoleColor trait
        scores: Full score distribution
        use_llm: Whether to use LLM API (requires OPENAI_API_KEY)
    
    Returns:
        Rewritten summary
    """
    if use_llm:
        llm_result = rewrite_summary_llm(summary, dominant_rolecolor, scores)
        if llm_result:
            return llm_result
    
    # Fallback to template-based approach
    return rewrite_summary_template(summary, dominant_rolecolor)

