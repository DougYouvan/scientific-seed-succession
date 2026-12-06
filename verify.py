"""Check the deposit's recorded observations and provenance with no new measurements."""
import hashlib
import json
import math
from pathlib import Path
from statistics import median


ROOT = Path(__file__).resolve().parent


def read_json(path):
    return json.loads(path.read_bytes())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(condition, what):
    if not condition:
        raise ValueError(what)


def main():
    first = ROOT / "executable-handoff"
    second = ROOT / "notebook-handoff"
    baseline = read_json(first / "observed-run.json")
    verify(digest(first / "seed.py") == baseline["handoff_file_hashes"]["method.py"], "Original method hash")
    verify(digest(second / "history.json") == baseline["handoff_file_hashes"]["history.json"], "Handoff notebook hash")
    verify(read_json(second / "history.json") == [baseline["parent"]["result"]], "First-generation record")

    for name in ("parent", "successor"):
        run = baseline[name]
        record = run["result"]
        observed = median(record["raw_ns"][-1])
        verify(observed == record["observed_ns"], name + " median")
        verify(abs(observed - record["predicted_ns"]) <= 0.4 * record["predicted_ns"], name + " forecast")
        expected = {"list": "proportional", "set": "flat"}[run["truth_revealed_by_scorer"]]
        verify(record["classification"] == expected, name + " classification")

    committed = second / "recorded/commit.json"
    trial = read_json(second / "recorded/observations.json")
    forecast = read_json(committed)
    verify(digest(committed) == trial["commit_hash"], "Forecast commitment hash")
    verify(forecast["forecast"] == trial["prediction"], "Forecast content")
    verify(forecast["utc"] < trial["held_out_started_utc"], "Forecast ordering")
    for name, expected in trial["input_hashes"].items():
        verify(digest(second / name) == expected, name + " source hash")
    training = trial["training_observations"]
    verify(len(training) == 80, "Training call count")
    held_out = trial["held_out"]
    verify([r["size"] for r in held_out] == [65536, 262144], "Held-out sizes")
    verify(all(64 <= r["n"] <= 32768 for r in training), "Training sizes")
    verify(0.30 <= trial["prediction"]["exponent"] <= 0.70, "Exponent criterion")
    for target, pred in zip(held_out, forecast["forecast"]["predicted_ns"], strict=True):
        actual = median(target["raw_ns"])
        error = abs(pred / actual - 1)
        verify(actual == target["median_ns"] and pred == target["prediction_ns"], "Held-out result")
        verify(math.isclose(error, target["fractional_error"]) and error <= 0.40, "Held-out error")
    print("Verified original notebook, investigator files, predictions, timing medians and test criteria.")


if __name__ == "__main__":
    main()
