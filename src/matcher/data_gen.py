import random
import json
from pathlib import Path
from datetime import datetime,timedelta

def generate_dataset(seed = 42):
    random.seed(seed)


    candidates = []
    cities = ["Lahore", "Karachi", "Islamabad", "Multan", "Faisalabad"]

    skills = ["Python","SQL","Java","JavaScript","Machine Learning","Deep Learning","FastAPI","C++","React","Node.js","python ","NodeJS",
              "FASTAPI","machine learning"]

    for i in range(300):
        city = random.choice(cities)

        candidate_skills = random.sample(skills, random.choices([1, 2, 3, 4], weights=[40, 30, 20, 10])[0])

        years_exp = random.choices(
            [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
            weights=[30, 15, 12, 10, 8, 6, 4, 3, 2, 2, 2, 1, 1, 1, 1, 1]
            )[0]

        candidate_id = f"CAND-{i+1:03d}"

        skills_text = ", ".join(candidate_skills)
        
        resume_text = f"Candidate has {years_exp} years of experience and skills in {skills_text}."

        candidate = {
        "candidate_id": candidate_id,
        "city": city,
        "years_exp": years_exp,
        "raw_skills": skills_text,
        "resume_text": resume_text
        }
        candidates.append(candidate)

    # ---------------------------------------------------
    jobs = []

    job_titles = ["Python Developer","Machine Learnin Engineer","Data Scientist","AI Engineer","Backend Developer","Frontend Developer"]

    job_skills =["Python","SQL","Java","JavaScript","Machine Learning","FASTAPI","Deep Learning","React","Node.js",]

    for i in range(60):
        title = random.choice(job_titles)

        required_skills = random.sample(job_skills,random.randint(2,4))
        preferred_skills = random.sample(job_skills,random.randint(1,3))

        # job_id
        job_id = f"JOB-{i+1:03d}"
        created_at = f"2026-{random.randint(7, 12):02d}-{random.randint(1, 28):02d}"

        job={
            "job_id":job_id,
            "title":title,
            "required_skills":required_skills,
            "preferred_skills":preferred_skills,
            "created_at": created_at
        }
        jobs.append(job)


    # ---------------------------------------------------

    applications = []

    start_date = datetime(2026,7,1)
    end_date = datetime(2026,12,31)
    date_range=(end_date - start_date).days

    for i in range(1200):
        candidate = random.choice(candidates)
        job = random.choice(jobs)
        applied_at = start_date + timedelta(
            days=random.randint(0, date_range)
            )
        shortlisted = random.choice([0, 1])
#    Create the application dictionary
        application = {
        "candidate_id": candidate["candidate_id"],
        "job_id": job["job_id"],
        "applied_at": applied_at.strftime("%Y-%m-%d"),
        "shortlisted": shortlisted
        }

        applications.append(application)


    return {
        "candidates":candidates,
        "jobs":jobs,
        "applications":applications
        }

def save_dataset(data):
    output_dir = Path("data/synthetic")
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(output_dir / "candidates.json", "w", encoding="utf-8") as file:
        json.dump(data["candidates"], file, indent=4)

    with open(output_dir / "jobs.json", "w", encoding="utf-8") as file:
        json.dump(data["jobs"], file, indent=4)

    with open(output_dir / "applications.json", "w", encoding="utf-8") as file:
        json.dump(data["applications"], file, indent=4)