
"""
Synthetic dataset generator for Resume Matcher AI.

Generates:
- 300 candidates
- 60 job postings
- 1,200 application outcomes

The same seed produces identical generated data.
Uses only Python standard-library modules.
"""

import json
import random
from datetime import date, timedelta
from pathlib import Path


# --------------------------------------------------
# Configuration
# --------------------------------------------------

DEFAULT_SEED = 42

CANDIDATE_COUNT = 300
JOB_COUNT = 60
OUTCOME_COUNT = 1200

# Fixed six-month synthetic period.
START_DATE = date(2025, 1, 1)
END_DATE = date(2025, 6, 30)

CITIES = [
    "Lahore", "Karachi", "Islamabad", "Rawalpindi",
    "Peshawar", "Multan", "Faisalabad", "Quetta",
]

SKILL_VARIANTS = {
    "Python": ["Python", "python ", " PYTHON"],
    "JavaScript": ["JavaScript", "javascript ", "JS"],
    "Node.js": ["Node.js", "NodeJS", "node.js "],
    "SQL": ["SQL", "sql ", " Sql"],
    "Django": ["Django", "django ", "DJANGO"],
    "React": ["React", "react ", "ReactJS"],
    "Machine Learning": [
        "Machine Learning", "machine learning ", "ML"
    ],
    "Data Analysis": ["Data Analysis", "data analysis ", "DataAnalytics"],
    "FastAPI": ["FastAPI", "fastapi ", "FASTAPI"],
    "Docker": ["Docker", "docker ", "DOCKER"],
    "Git": ["Git", "git ", "GIT"],
    "HTML": ["HTML", "html ", "Html5"],
    "CSS": ["CSS", "css ", "Css3"],
    "Pandas": ["Pandas", "pandas ", "PANDAS"],
    "NumPy": ["NumPy", "numpy ", "NUMPY"],
}

CANONICAL_SKILLS = list(SKILL_VARIANTS.keys())

JOB_TITLES = [
    "Python Developer",
    "Backend Developer",
    "Frontend Developer",
    "Data Analyst",
    "Machine Learning Engineer",
    "AI Engineer",
    "Full Stack Developer",
    "Software Engineer",
]

RESUME_TEMPLATES = [
    "{name} is interested in {skills}. "
    "Experience: {experience} years. Based in {city}.",

    "Candidate {name} has worked with {skills}. "
    "{experience} years of professional experience.",

    "{name} has a background in {skills}. "
    "Currently located in {city}.",

    "Fresh graduate {name} with knowledge of {skills}. "
    "Looking for an entry-level opportunity.",
]


# --------------------------------------------------
# Helper functions
# --------------------------------------------------

def random_date(rng, start, end):
    """Return a reproducible random date within a date range."""

    days = (end - start).days
    return start + timedelta(days=rng.randint(0, days))


def generate_raw_skills(rng, fresh_graduate=False):
    """Generate realistic, intentionally messy skill lists."""

    if fresh_graduate:
        skill_count = rng.randint(1, 3)
    else:
        skill_count = rng.randint(2, 7)

    selected_skills = rng.sample(
        CANONICAL_SKILLS,
        k=skill_count
    )

    return [
        rng.choice(SKILL_VARIANTS[skill])
        for skill in selected_skills
    ]


# --------------------------------------------------
# Candidate generation
# --------------------------------------------------

def generate_candidates(rng):
    """Generate synthetic candidate records."""

    candidates = []

    for number in range(1, CANDIDATE_COUNT + 1):

        fresh_graduate = rng.random() < 0.30

        if fresh_graduate:
            years_exp = 0
        else:
            years_exp = rng.randint(1, 15)

        name = f"Candidate {number}"
        city = rng.choice(CITIES)

        raw_skills = generate_raw_skills(
            rng,
            fresh_graduate=fresh_graduate
        )

        resume_text = rng.choice(RESUME_TEMPLATES).format(
            name=name,
            skills=", ".join(raw_skills),
            experience=years_exp,
            city=city,
        )

        candidates.append({
            "candidate_id": f"C{number:04d}",
            "city": city,
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text,
        })

    return candidates


# --------------------------------------------------
# Job generation
# --------------------------------------------------

def generate_jobs(rng):
    """Generate synthetic job postings."""

    jobs = []

    for number in range(1, JOB_COUNT + 1):

        required_count = rng.randint(2, 5)
        required_skills = rng.sample(
            CANONICAL_SKILLS,
            k=required_count
        )

        remaining_skills = [
            skill
            for skill in CANONICAL_SKILLS
            if skill not in required_skills
        ]

        preferred_count = rng.randint(
            0,
            min(3, len(remaining_skills))
        )

        preferred_skills = rng.sample(
            remaining_skills,
            k=preferred_count
        )

        jobs.append({
            "job_id": f"J{number:04d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_date(
                rng,
                START_DATE,
                START_DATE + timedelta(days=6)
            ).isoformat(),
        })

    return jobs


# --------------------------------------------------
# Application outcome generation
# --------------------------------------------------

def generate_outcomes(rng, candidates, jobs):
    """Generate candidate-job application outcomes."""

    possible_pairs = [
        (candidate, job)
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(
        possible_pairs,
        k=OUTCOME_COUNT
    )

    outcomes = []

    for candidate, job in selected_pairs:

        applied_at = random_date(
            rng,
            START_DATE + timedelta(days=7),
            END_DATE
        )

        # A simple synthetic label, not an ML prediction.
        shortlisted = rng.choice([0, 1])

        outcomes.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied_at.isoformat(),
            "shortlisted": shortlisted,
        })

    return outcomes


# --------------------------------------------------
# Main dataset generator
# --------------------------------------------------

def generate_dataset(seed=DEFAULT_SEED):
    """
    Generate all datasets using a fixed random seed.

    Returns a dictionary containing all three datasets.
    """

    rng = random.Random(seed)

    candidates = generate_candidates(rng)
    jobs = generate_jobs(rng)
    outcomes = generate_outcomes(rng, candidates, jobs)

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes,
    }


# --------------------------------------------------
# JSONL file saving
# --------------------------------------------------

def save_jsonl(records, file_path):
    """Write records to a JSON Lines file."""

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with file_path.open(
        "w",
        encoding="utf-8",
        newline="\n"
    ) as file:

        for record in records:
            line = json.dumps(
                record,
                sort_keys=True,
                ensure_ascii=False
            )
            file.write(line + "\n")


def save_dataset(dataset, output_dir):
    """Save all generated datasets as JSONL files."""

    save_jsonl(
        dataset["candidates"],
        output_dir / "candidates.jsonl"
    )

    save_jsonl(
        dataset["jobs"],
        output_dir / "jobs.jsonl"
    )

    save_jsonl(
        dataset["outcomes"],
        output_dir / "outcomes.jsonl"
    )


# --------------------------------------------------
# Program entry point
# --------------------------------------------------

def main():
    dataset = generate_dataset(seed=DEFAULT_SEED)

    project_root = Path(__file__).resolve().parents[2]
    output_dir = project_root / "data" / "synthetic"

    save_dataset(dataset, output_dir)

    print("Synthetic dataset generation completed.")
    print(f"Candidates: {len(dataset['candidates'])}")
    print(f"Jobs: {len(dataset['jobs'])}")
    print(f"Outcomes: {len(dataset['outcomes'])}")
    print(f"Seed: {DEFAULT_SEED}")
    print(f"Output directory: {output_dir}")


if __name__ == "__main__":
    main()
