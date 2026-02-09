"""
Resume RoleColor Scoring Module

This module scores resumes across the four RoleColor traits based on keyword presence.
"""

import re
from typing import Dict, Optional
from rolecolor_keywords import ROLE_COLOR_KEYWORDS, get_all_keywords


def normalize_text(text: str) -> str:
    """
    Normalize text for keyword matching.
    
    Args:
        text: Raw text string
    
    Returns:
        Lowercase text with punctuation handled
    """
    # Convert to lowercase
    text = text.lower()
    # Replace common punctuation with spaces
    text = re.sub(r'[^\w\s]', ' ', text)
    # Normalize whitespace
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def count_keyword_matches(text: str, keywords: list) -> int:
    """
    Count how many keywords appear in the text.
    
    Args:
        text: Normalized text to search
        keywords: List of keywords to search for
    
    Returns:
        Number of unique keywords found
    """
    normalized_text = normalize_text(text)
    found_keywords = set()
    
    for keyword in keywords:
        # Use word boundaries to avoid partial matches
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        if re.search(pattern, normalized_text):
            found_keywords.add(keyword.lower())
    
    return len(found_keywords)


def score_resume(text: str, keywords_dict: Optional[Dict[str, list]] = None) -> Dict[str, float]:
    """
    Score a resume across all four RoleColors.
    
    Args:
        text: Raw resume text
        keywords_dict: Optional dictionary of keywords to use (if None, uses fixed keywords)
    
    Returns:
        Dictionary mapping RoleColor names to normalized scores (0.0 to 1.0)
    """
    # Use provided keywords or fall back to fixed keywords
    if keywords_dict is None:
        keywords_dict = ROLE_COLOR_KEYWORDS
    else:
        # Ensure we have all four RoleColors
        for role in ROLE_COLOR_KEYWORDS.keys():
            if role not in keywords_dict or not keywords_dict[role]:
                keywords_dict[role] = ROLE_COLOR_KEYWORDS[role]
    
    normalized_text = normalize_text(text)
    raw_scores = {}
    
    # Count keyword matches for each RoleColor
    for role_color, keywords in keywords_dict.items():
        match_count = count_keyword_matches(normalized_text, keywords)
        # Normalize by total number of keywords (to account for different keyword list sizes)
        # Add small smoothing factor to avoid zero scores
        raw_scores[role_color] = match_count / len(keywords) if keywords else 0
    
    # Normalize scores to sum to 1.0 (probability distribution)
    total_score = sum(raw_scores.values())
    
    if total_score == 0:
        # If no matches found, return equal distribution
        return {role: 0.25 for role in keywords_dict.keys()}
    
    normalized_scores = {
        role: score / total_score 
        for role, score in raw_scores.items()
    }
    
    return normalized_scores


def get_dominant_rolecolor(scores: Dict[str, float]) -> str:
    """
    Get the RoleColor with the highest score.
    
    Args:
        scores: Dictionary of RoleColor scores
    
    Returns:
        Name of the dominant RoleColor
    """
    return max(scores.items(), key=lambda x: x[1])[0]

