from src.matcher.data_gen import generate_dataset

def test_candidate_count():
    data = generate_dataset(seed=42)

    assert len(data["candidates"]) == 300

def test_job_count():
    data = generate_dataset(seed=42)

    assert len(data["jobs"]) == 60

def test_application_count():
    data = generate_dataset(seed=42)

    assert len(data["applications"]) == 1200

def test_reproducibility():
    data1 = generate_dataset(seed=42)
    data2 = generate_dataset(seed=42)

    assert data1 == data2

def test_candidate_fields():
    data = generate_dataset(seed=42)

    required_fields = {
        "candidate_id",
        "city",
        "years_exp",
        "raw_skills",
        "resume_text"
    }

    for candidate in data["candidates"]:
        assert required_fields.issubset(candidate.keys())

def test_job_fields():
    data = generate_dataset(seed=42)

    required_fields = {
        "job_id",
        "title",
        "required_skills",
        "preferred_skills",
        "created_at"
    }

    for job in data["jobs"]:
        assert required_fields.issubset(job.keys())

def test_application_fields():
    data = generate_dataset(seed=42)

    required_fields = {
        "candidate_id",
        "job_id",
        "applied_at",
        "shortlisted"
    }

    for application in data["applications"]:
        assert required_fields.issubset(application.keys())