import json

from matcher.data_gen import generate

FILES = ["candidates.jsonl", "jobs.jsonl", "outcomes.jsonl"]


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_two_runs_are_identical(tmp_path):
    generate(tmp_path / "run1")
    generate(tmp_path / "run2")
    for name in FILES:
        first = (tmp_path / "run1" / name).read_bytes()
        second = (tmp_path / "run2" / name).read_bytes()
        assert first == second


def test_row_counts(tmp_path):
    generate(tmp_path)
    counts = [len(read_jsonl(tmp_path / name)) for name in FILES]
    assert counts == [300, 60, 1200]


def test_outcomes_are_valid(tmp_path):
    generate(tmp_path)
    jobs = {job["job_id"]: job for job in read_jsonl(tmp_path / "jobs.jsonl")}
    for row in read_jsonl(tmp_path / "outcomes.jsonl"):
        assert row["shortlisted"] in (0, 1)
        assert row["applied_at"] >= jobs[row["job_id"]]["created_at"]