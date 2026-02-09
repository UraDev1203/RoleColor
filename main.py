"""
RoleColorAI - Main Script

This script processes resumes to:
1. Score them across four RoleColor traits
2. Rewrite the summary to align with the dominant RoleColor
"""

import sys
import os
import re

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # python-dotenv not installed, will use system env vars

from rolecolor_scorer import score_resume, get_dominant_rolecolor
from resume_rewriter import rewrite_summary
from rolecolor_keywords import extract_keywords_from_openai, ROLE_COLOR_KEYWORDS


def load_resume_text(filepath: str) -> str:
    """
    Load resume text from a file.
    
    Args:
        filepath: Path to resume text file
    
    Returns:
        Resume text content
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def extract_summary(resume_text: str) -> str:
    """
    Extract summary section from resume text.
    Looks for SUMMARY section or takes first substantial paragraph.
    
    Args:
        resume_text: Full resume text
    
    Returns:
        Summary text
    """
    # Try to find SUMMARY section
    summary_keywords = ['summary', 'profile', 'objective', 'about']
    lines = resume_text.split('\n')
    
    for i, line in enumerate(lines):
        line_lower = line.lower().strip()
        # Check if this line is a summary header
        # Check if this line is a summary header (exact match or standalone word)
        is_header = False
        for keyword in summary_keywords:
            if line_lower == keyword or line_lower == keyword.upper():
                is_header = True
                break
        
        if is_header:
            # Collect lines after the header until next section or blank line
            summary_lines = []
            for j in range(i + 1, len(lines)):
                next_line = lines[j].strip()
                if not next_line:
                    break
                # Stop if we hit another section header (all caps or common headers)
                next_lower = next_line.lower()
                if (next_line.isupper() and len(next_line) > 3 and next_line != next_line.lower()) or \
                   any(header in next_lower for header in ['experience', 'education', 'skills', 'projects']):
                    break
                # Skip if this line is just a header word
                if next_lower not in summary_keywords:
                    summary_lines.append(next_line)
            
            if summary_lines:
                summary = ' '.join(summary_lines)
                # Remove any remaining header words (case-insensitive)
                summary_lower = summary.lower()
                for keyword in summary_keywords:
                    # Remove keyword if it appears as a standalone word
                    pattern = r'\b' + re.escape(keyword) + r'\b'
                    summary = re.sub(pattern, '', summary, flags=re.IGNORECASE)
                # Clean up extra whitespace
                summary = ' '.join(summary.split())
                summary = summary.strip()
                # Limit to first few sentences if too long
                sentences = [s.strip() for s in summary.split('.') if s.strip()]
                if len(sentences) > 6:
                    summary = '. '.join(sentences[:6])
                    if not summary.endswith('.'):
                        summary += '.'
                return summary
    
    # Fallback: look for first substantial paragraph (more than 50 chars)
    paragraphs = [p.strip() for p in resume_text.split('\n\n') if p.strip() and len(p.strip()) > 50]
    
    if paragraphs:
        summary = paragraphs[0]
        # Limit to first few sentences if too long
        sentences = summary.split('.')
        if len(sentences) > 4:
            summary = '. '.join(sentences[:4]) + '.'
        return summary
    
    # Last resort: take first 300 characters
    return resume_text[:300].strip()


def main():
    """Main execution function."""
    import os
    
    # Check for command line argument
    if len(sys.argv) > 1:
        resume_file = sys.argv[1]
    else:
        # Default to sample resume
        resume_file = "sample_resume.txt"
    
    # Check if file exists
    if not os.path.exists(resume_file):
        print(f"Resume file '{resume_file}' not found.")
        print("Usage: python main.py [resume_file.txt]")
        print(f"Using default sample resume...")
        resume_file = "sample_resume.txt"
        if not os.path.exists(resume_file):
            print("Error: sample_resume.txt not found. Please provide a resume file.")
            sys.exit(1)
    
    # Load resume
    print(f"Loading resume from: {resume_file}")
    resume_text = load_resume_text(resume_file)
    
    # Extract summary
    original_summary = extract_summary(resume_text)
    print("\n" + "="*60)
    print("ORIGINAL SUMMARY:")
    print("="*60)
    print(original_summary)
    
    # Extract keywords from OpenAI (if API key available)
    print("\n" + "="*60)
    print("EXTRACTING KEYWORDS...")
    print("="*60)
    api_key = os.getenv("OPENAI_API_KEY")
    dynamic_keywords = None
    
    if api_key and api_key.strip():
        print("Using OpenAI to extract RoleColor keywords from resume...")
        dynamic_keywords = extract_keywords_from_openai(resume_text)
        if dynamic_keywords:
            print("[SUCCESS] Successfully extracted keywords from OpenAI")
            print("\nExtracted Keywords:")
            print("-" * 60)
            for role_color, keywords in dynamic_keywords.items():
                print(f"{role_color:12s}: {len(keywords)} keywords")
                # Show first 5 keywords as preview
                preview = ", ".join(keywords[:5])
                if len(keywords) > 5:
                    preview += f" ... (+{len(keywords) - 5} more)"
                print(f"             Preview: {preview}")
        else:
            print("[WARNING] OpenAI keyword extraction failed, using fixed keywords")
    else:
        print("No OpenAI API key found, using fixed keyword groups")
    
    # Score resume
    print("\n" + "="*60)
    print("SCORING RESUME...")
    print("="*60)
    scores = score_resume(resume_text, keywords_dict=dynamic_keywords)
    
    # Display scores
    print("\nRoleColor Score Distribution:")
    print("-" * 60)
    for role_color, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
        print(f"{role_color:12s}: {score:.2%} ({score:.4f})")
    
    # Get dominant RoleColor
    dominant = get_dominant_rolecolor(scores)
    print(f"\nDominant RoleColor: {dominant} ({scores[dominant]:.2%})")
    
    # Rewrite summary
    print("\n" + "="*60)
    print("REWRITING SUMMARY...")
    print("="*60)
    
    # Try LLM first if API key is available, fallback to template
    api_key = os.getenv("OPENAI_API_KEY")
    use_llm = api_key is not None and api_key.strip() != ""
    
    if use_llm:
        print("Using OpenAI API for summary rewriting...")
    else:
        print("Using template-based rewriting (set OPENAI_API_KEY in .env for LLM rewriting)...")
    
    rewritten_summary = rewrite_summary(
        original_summary, 
        dominant, 
        scores, 
        use_llm=use_llm
    )
    
    print("\nRewritten Summary (aligned to {}):".format(dominant))
    print("-" * 60)
    print(rewritten_summary)
    print("\n" + "="*60)
    
    # Save output
    output_file = "output.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("RoleColorAI - Resume Analysis Results\n")
        f.write("="*60 + "\n\n")
        f.write("KEYWORD SOURCE:\n")
        f.write("-"*60 + "\n")
        if dynamic_keywords:
            f.write("Dynamic keywords extracted from OpenAI\n")
            f.write("\nExtracted Keywords:\n")
            for role_color, keywords in dynamic_keywords.items():
                f.write(f"{role_color:12s}: {len(keywords)} keywords\n")
                f.write(f"             {', '.join(keywords[:10])}")
                if len(keywords) > 10:
                    f.write(f" ... (+{len(keywords) - 10} more)")
                f.write("\n")
        else:
            f.write("Fixed keyword groups (fallback)\n")
        f.write("\n" + "="*60 + "\n\n")
        f.write("ORIGINAL SUMMARY:\n")
        f.write("-"*60 + "\n")
        f.write(original_summary + "\n\n")
        f.write("ROLECOLOR SCORES:\n")
        f.write("-"*60 + "\n")
        for role_color, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
            f.write(f"{role_color:12s}: {score:.2%}\n")
        f.write(f"\nDominant RoleColor: {dominant}\n\n")
        f.write("REWRITTEN SUMMARY:\n")
        f.write("-"*60 + "\n")
        f.write(rewritten_summary + "\n")
    
    print(f"\nResults saved to: {output_file}")


if __name__ == "__main__":
    main()

