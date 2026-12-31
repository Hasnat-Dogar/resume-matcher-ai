
"""Tests for synthetic dataset generation."""

from matcher.data_gen import generate_dataset,save_dataset


def test_reproducibility():
    """Same seed must produce identical datasets."""

    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_counts():
    """Verify that all datasets have the required record counts."""

    dataset = generate_dataset(seed=42)

    assert len(dataset["candidates"]) == 300
    assert len(dataset["jobs"]) == 60
    assert len(dataset["outcomes"]) == 1200


def test_outcome_references():
    """Every outcome must reference an existing candidate and job."""

    dataset = generate_dataset(seed=42)

    candidate_ids = {
        candidate["candidate_id"]
        for candidate in dataset["candidates"]
    }

    job_ids = {
        job["job_id"]
        for job in dataset["jobs"]
    }

    for outcome in dataset["outcomes"]:
        assert outcome["candidate_id"] in candidate_ids
        assert outcome["job_id"] in job_ids



def test_jsonl_byte_identical(tmp_path):
    """Two runs with the same seed must produce identical files."""

    dataset1 = generate_dataset(seed=42)
    dataset2 = generate_dataset(seed=42)

    output1 = tmp_path / "run1"
    output2 = tmp_path / "run2"

    save_dataset(dataset1, output1)
    save_dataset(dataset2, output2)

    for filename in [
        "candidates.jsonl",
        "jobs.jsonl",
        "outcomes.jsonl",
    ]:
        file1 = (output1 / filename).read_bytes()
        file2 = (output2 / filename).read_bytes()

        assert file1 == file2
