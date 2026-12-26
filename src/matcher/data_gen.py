import json
import random
from pathlib import Path
from datetime import datetime, timedelta

SEED = 42
OUT_DIR = Path("data/synthetic")
CITIES = ["Karachi", "Lahore", "Islamabad"]
SKILLS = ["Python", "python ", "Node.js", "NodeJS", "SQL"]

START_DATE = datetime(2026, 1, 1)
END_DATE = datetime(2026, 6, 30)
JOB_TITLES = ["Backend Developer", "Data Analyst", "ML Engineer", "Web Developer"]
JOB_SKILLS = ["Python", "Node.js", "SQL", "Docker", "React"]


def make_candidate(rng, number):
    is_fresh_grad = rng.random() < 0.2
    if is_fresh_grad:
        years = 0
        skills = rng.sample(SKILLS, k=rng.randint(0, 1))
        text = "Fresh graduate."
    else:
        years = rng.randint(1, 10)
        skills = rng.sample(SKILLS, k=rng.randint(2, 4))
        text = f"{years} years of experience. Skills: {', '.join(skills)}."

    return {
        "candidate_id": f"C{number:04d}",
        "city": rng.choice(CITIES),
        "years_exp": years,
        "raw_skills": skills,
        "resume_text": text,
    }

def make_job(rng, number):
    skills = rng.sample(JOB_SKILLS, k=4)
    created = START_DATE + timedelta(days=rng.randint(0, 89))
    return {
        "job_id": f"J{number:03d}",
        "title": rng.choice(JOB_TITLES),
        "required_skills": skills[:2],
        "preferred_skills": skills[2:],
        "created_at": created.isoformat(),
    }

def make_outcome(rng, candidate, job):
    created = datetime.fromisoformat(job["created_at"])
    days_left = (END_DATE - created).days
    applied = created + timedelta(days=rng.randint(0, days_left))

    owned = [skill.strip().lower() for skill in candidate["raw_skills"]]
    matched = 0
    for skill in job["required_skills"]:
        if skill.lower() in owned:
            matched += 1
    chance = 0.1 + 0.3 * matched

    return {
        "candidate_id": candidate["candidate_id"],
        "job_id": job["job_id"],
        "applied_at": applied.isoformat(),
        "shortlisted": 1 if rng.random() < chance else 0,
    }

def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")


def generate(out_dir):
    rng = random.Random(SEED)
    candidates = []
    for number in range(1, 301):
        candidates.append(make_candidate(rng, number))

    jobs = []
    for number in range(1, 61):
        jobs.append(make_job(rng, number))

    pairs = [(c, j) for c in candidates for j in jobs]
    outcomes = []
    for candidate, job in rng.sample(pairs, 1200):
        outcomes.append(make_outcome(rng, candidate, job))

    write_jsonl(out_dir / "candidates.jsonl", candidates)
    write_jsonl(out_dir / "jobs.jsonl", jobs)
    write_jsonl(out_dir / "outcomes.jsonl", outcomes)
    print("Selesai:", len(candidates), "kandidat,", len(jobs), "lowongan,", len(outcomes), "lamaran")


if __name__ == "__main__":
    generate(OUT_DIR)