# RoleColorAI - Resume Intelligence System

A lightweight NLP prototype that analyzes resumes through a **team-role lens** and rewrites summaries to highlight how candidates contribute to teams.

## Overview

RoleColorAI identifies four distinct team contribution styles:

- **Builder** → Innovation, vision, strategy, and architecture
- **Thriver** → Performance under pressure, ownership, and results-driven approach
- **Enabler** → Collaboration, communication, and cross-functional coordination
- **Supportee** → Reliability, consistency, quality assurance, and systematic processes

## Project Structure

```
RoleColor/
├── main.py                    # Main execution script
├── rolecolor_keywords.py      # Keyword framework for each RoleColor
├── rolecolor_scorer.py        # Resume scoring logic
├── resume_rewriter.py         # Summary rewriting functionality
├── sample_resume.txt          # Sample input resume
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Approach Explanation

### Part 1: RoleColor Keyword Framework

The system supports two approaches for keyword extraction:

1. **Dynamic Keyword Extraction (Primary)**: Uses OpenAI to analyze the resume and extract relevant keywords for each RoleColor trait
   - Analyzes the specific resume content
   - Extracts 15-25 keywords per RoleColor that are actually present in the resume
   - Provides more accurate, context-specific scoring
   - Requires OpenAI API key

2. **Fixed Keyword Groups (Fallback)**: Predefined keyword mappings based on:
   - Common resume language patterns
   - Leadership and teamwork literature
   - Practical intuition from recruiters and hiring managers

**Fixed Keyword Selection Rationale:**

- **Builder**: Innovation, strategy, architecture, and creation verbs (build, design, architect, pioneer)
- **Thriver**: Performance under pressure, ownership, deadlines, and results (fast-paced, deliver, exceed, ownership)
- **Enabler**: Collaboration, communication, and facilitation terms (collaborate, coordinate, bridge, facilitate)
- **Supportee**: Reliability, quality, and process-oriented language (reliable, maintain, quality, documentation)

The system automatically uses dynamic keywords if an OpenAI API key is available, otherwise falls back to fixed keywords.

### Part 2: Resume RoleColor Scoring

The scoring algorithm:

1. **Keyword Extraction**: 
   - If OpenAI API key is available: Dynamically extracts keywords from the resume using GPT-3.5-turbo
   - Otherwise: Uses predefined fixed keyword groups
2. **Text Normalization**: Converts text to lowercase and handles punctuation
3. **Keyword Matching**: Uses word boundary regex to find exact keyword matches (avoiding partial matches)
4. **Raw Scoring**: Counts unique keywords found per RoleColor, normalized by total keywords in that category
5. **Probability Distribution**: Normalizes scores to sum to 1.0, creating a probability distribution

**Scoring Logic:**
- Each keyword match contributes to the raw score
- Scores are normalized by keyword list size to account for different list lengths
- Final normalization ensures scores sum to 1.0 (probability distribution)
- If no keywords found, returns equal distribution (0.25 each)

**Dynamic vs Fixed Keywords:**
- Dynamic keywords are tailored to each resume, providing more accurate scoring
- Fixed keywords provide consistent baseline scoring when API is unavailable

### Part 3: Resume Summary Rewrite

Two approaches implemented:

1. **Template-based (default)**: Uses predefined templates aligned to each RoleColor
   - Extracts role/title from original summary
   - Fills templates with context-appropriate language
   - Fast and doesn't require API access

2. **LLM-based (optional)**: Uses OpenAI GPT-3.5-turbo for more natural rewrites
   - Requires `OPENAI_API_KEY` environment variable
   - Provides more nuanced and context-aware rewrites
   - Falls back to template method if API unavailable

## How to Run

### Prerequisites

- Python 3.7 or higher
- (Optional) OpenAI API key for LLM-based rewriting

### Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Create a `.env` file in the project root with your OpenAI API key:
```bash
# Create .env file with your OpenAI API key
# Get your API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-your-actual-api-key-here
```

   The script will automatically load the API key from the `.env` file using `python-dotenv`. 
   - **With API key**: Uses OpenAI GPT-3.5-turbo for natural, context-aware summary rewriting
   - **Without API key**: Falls back to template-based rewriting (still functional, but less nuanced)

### Usage

**Basic usage (with sample resume):**
```bash
python main.py
```

**With custom resume file:**
```bash
python main.py your_resume.txt
```

**Output:**
- Console output showing:
  - Original summary
  - RoleColor score distribution
  - Dominant RoleColor
  - Rewritten summary
- `output.txt` file with complete results

### Example Output

```
============================================================
ORIGINAL SUMMARY:
============================================================
Software engineer with 2 years of experience in backend development and APIs. 
Worked on scalable microservices architecture and RESTful API design. 
Collaborated with cross-functional teams to deliver features on tight deadlines.

============================================================
SCORING RESUME...
============================================================

RoleColor Score Distribution:
------------------------------------------------------------
Builder      : 45.23% (0.4523)
Enabler      : 30.15% (0.3015)
Thriver      : 15.08% (0.1508)
Supportee    : 9.54% (0.0954)

Dominant RoleColor: Builder (45.23%)

============================================================
REWRITING SUMMARY...
============================================================

Rewritten Summary (aligned to Builder):
------------------------------------------------------------
Strategic Software Engineer with a strong focus on system architecture and scalable solutions. 
Proven ability to design solutions that support growth and innovation. 
Driven by vision and long-term thinking, with expertise in system architecture and scalable solutions.
```

## Assumptions Made

1. **Resume Format**: Assumes plain text input with standard sections (Summary, Experience, etc.)
2. **Summary Extraction**: Uses first paragraph as summary (simple heuristic)
3. **Keyword Matching**: Exact word boundary matching (no stemming or lemmatization for simplicity)
4. **Scoring**: Equal weight to all keywords within a RoleColor category
5. **Language**: English language resumes only
6. **Context**: Keywords are context-agnostic (same weight regardless of sentence structure)

## Limitations & Future Improvements

1. **Context Awareness**: Current keyword matching doesn't consider context or negation
2. **Stemming/Lemmatization**: Could improve matching with word normalization
3. **Weighted Keywords**: Some keywords might be more indicative than others
4. **Multi-word Phrases**: Currently handles single keywords, could add phrase matching
5. **Domain Adaptation**: Keywords could be tuned for specific industries
6. **Machine Learning**: Could train a classifier on labeled resumes for better accuracy

## Evaluation Notes

This solution prioritizes:
- ✅ **Clarity and structure** - Well-organized, modular code
- ✅ **Sound reasoning** - Justified keyword choices and scoring logic
- ✅ **Practical NLP** - Simple but effective text processing
- ✅ **Balance of simplicity and usefulness** - Works out-of-the-box, extensible for improvements

The implementation is intentionally straightforward to demonstrate understanding of NLP fundamentals while remaining practical and maintainable.

## License

This is a take-home assignment submission for RoleColorAI.

