"""
RoleColor Keyword Framework

This module defines keyword mappings for each RoleColor trait.
Keywords are based on common language patterns found in resumes that indicate
different team contribution styles.
"""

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


def get_keywords_for_role(role_color: str) -> list:
    """
    Get keywords for a specific RoleColor.
    
    Args:
        role_color: One of "Builder", "Thriver", "Enabler", "Supportee"
    
    Returns:
        List of keywords for the specified RoleColor
    """
    return ROLE_COLOR_KEYWORDS.get(role_color, [])


def get_all_keywords() -> dict:
    """
    Get all keyword mappings.
    
    Returns:
        Dictionary mapping RoleColor names to keyword lists
    """
    return ROLE_COLOR_KEYWORDS.copy()

