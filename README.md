# Smart Resume-to-Job Matching Assistant

An AI-powered project that aims to match candidates with suitable job opportunities using resume skills, job requirements, and machine learning techniques.

## Project Objectives

- Generate synthetic candidate, job, and application datasets.
- Clean and standardize candidate skills.
- Match candidates with relevant job opportunities.
- Rank candidates based on job requirements.
- Build an API for resume-to-job matching.

## Dataset

The project uses synthetic data generated with Python.

| Dataset | Records |
|---|---:|
| Candidates | 300 |
| Jobs | 60 |
| Applications | 1,200 |

The generated data is stored in `data/synthetic/` as three JSON files:

- `candidates.json`
- `jobs.json`
- `applications.json`

The generator supports a fixed random seed to ensure reproducibility.

## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install the required dependencies.

```bash
pip install -r requirements.txt

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       └── data_gen.py
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
│       ├── candidates.json
│       ├── jobs.json
│       └── applications.json
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Quality Checks

- Dataset generation is deterministic when using the same random seed.
- Candidate, job, and application record counts are verified.
- Required fields are checked through automated tests.
- All 7 automated tests pass successfully.