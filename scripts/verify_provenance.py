"""Verify the files of release v4.0.0 against the hashes written by the runs themselves.

Usage (from the repository root):  python scripts/verify_provenance.py
Standard library only. Checks:
  1. every file listed in provenance/DRIVE_TO_REPO_MAP.csv is present with the listed size and SHA-256;
  2. every file that a run listed in its own SHA256SUMS.csv and that is shipped here has that SHA-256;
  3. each run summary has the SHA-256 recorded in the FINAL_RECEIPT.json of its step;
  4. the fold file, the IXI subject selection and the Step 2B frozen fit match the pins quoted in the README.
Files a run hashed but that are not shipped (weights, PNG archives, logs, resumable chunks) are counted, not failed.
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROV = ROOT / "provenance"
STEP_DIR = {"step1": "step1_overlap_ixi", "step2a": "step2a_checkpoint_grid",
            "step2b": "step2b_snr_crossover", "step2c": "step2c_lesion_and_task"}
PINS = {
    "folds": "482f4aa35892c1bffc5d1e62f1068b1a9636fca81e7bfb8170ffde2880dc7f4a",
    "ixi_selection": "3c64b3b6dfe2d18a06a5235bd83fb5cd6e2552df606053d9070b2455d2db3b87",
    "frozen_fit_receipt": "7c4f28fd2b9faaacb3cb965dd36a5c636f7f1612bcfd940f422e6babb47c78be",
    "frozen_calibration": "1464c429cffaafe50ac3a5500e985c5625a7f6310695b5faca3c5f739cdc4734",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def digest(obj) -> str:  # the canonical-JSON digest used by the Step 2B notebook (seal_json)
    text = json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False, default=str)
    return hashlib.sha256(text.encode()).hexdigest()


def main() -> int:
    failures = []
    cache = {}

    # 1. the map
    drive_to_repo = {}
    with open(PROV / "DRIVE_TO_REPO_MAP.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not row["repo_path"]:
                continue
            path = ROOT / row["repo_path"]
            drive_to_repo[row["drive_path"]] = row["repo_path"]
            if not path.is_file():
                failures.append(f"missing: {row['repo_path']}")
                continue
            cache[row["repo_path"]] = sha256(path)
            if cache[row["repo_path"]] != row["sha256"] or path.stat().st_size != int(row["bytes"]):
                failures.append(f"changed since it was copied from Drive: {row['repo_path']}")
    print(f"[1] map: {len(drive_to_repo)} files present and unchanged" if not failures else "[1] map: FAIL")

    # 2. the runs' own checksum inventories
    for step, folder in STEP_DIR.items():
        checked = absent = 0
        with open(PROV / f"SHA256SUMS_{step}.csv", newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                rel = row.get("path") or row.get("relative_path")
                repo_path = drive_to_repo.get(f"{folder}/{rel}")
                if repo_path is None or repo_path not in cache:
                    absent += 1
                    continue
                checked += 1
                if cache[repo_path] != row["sha256"]:
                    failures.append(f"{step}: {repo_path} differs from the run's SHA256SUMS.csv")
        print(f"[2] {step}: {checked} shipped files match the run's inventory; {absent} listed files are not shipped")

    # 3. summaries against receipts
    for step in STEP_DIR:
        receipt = json.loads((PROV / step / "FINAL_RECEIPT.json").read_text(encoding="utf-8"))
        summary = ROOT / "summaries" / f"{step.upper()}_SUMMARY.txt"
        ok = sha256(summary) == receipt["summary_sha256"]
        if not ok:
            failures.append(f"{summary.name}: SHA-256 differs from {step}/FINAL_RECEIPT.json")
        print(f"[3] {summary.name}: {'matches' if ok else 'DIFFERS FROM'} its receipt")

    # 4. pins
    folds = sha256(PROV / "folds.csv")
    stated = json.loads((PROV / "folds.sha256.json").read_text(encoding="utf-8"))["sha256"]
    if not folds == stated == PINS["folds"]:
        failures.append("folds.csv: SHA-256 does not match the pin")
    selection = sha256(ROOT / "tables/step1/ixi/selected_150_before_scoring.csv")
    pinned = json.loads((PROV / "SOURCE_PINS.json").read_text(encoding="utf-8"))["ixi"]["selection_sha256"]
    if not selection == pinned == PINS["ixi_selection"]:
        failures.append("IXI selection: SHA-256 does not match the pin")
    sealed = json.loads((PROV / "frozen_fit/FROZEN_PREDICTION.json").read_text(encoding="utf-8"))
    if not digest(sealed["payload"]) == sealed["sha256"] == PINS["frozen_fit_receipt"]:
        failures.append("FROZEN_PREDICTION.json: seal does not match the pin")
    calibration = json.loads((PROV / "frozen_fit/frozen_calibration.json").read_text(encoding="utf-8"))
    if calibration["integrity_sha256"] != PINS["frozen_calibration"]:
        failures.append("frozen_calibration.json: integrity hash does not match the pin")
    print("[4] pins: folds, IXI selection, frozen fit receipt, frozen calibration checked")

    if failures:
        print("\n".join(["", "FAILURES:"] + failures))
        return 1
    print("\n[PASS] Provenance verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
