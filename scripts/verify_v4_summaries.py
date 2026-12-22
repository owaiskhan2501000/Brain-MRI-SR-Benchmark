"""Verify the five Stage 1 run summaries shipped with release v4.0.0.

Usage (from the repository root):  python scripts/verify_v4_summaries.py
Checks: every cell PASS, every step COMPLETE, one HR fingerprint across steps,
and the headline numbers quoted in the README. Standard library only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "summaries"
EXPECT = {  # file -> (number of cells that print "CELL n RESULT", completion line)
    "STEP0_SUMMARY.txt": (7, "STEP 0 COMPLETE : YES"),
    "STEP1_SUMMARY.txt": (10, "STEP 1 COMPLETE : YES"),
    "STEP2A_SUMMARY.txt": (8, "STEP 2A COMPLETE : YES"),
    "STEP2B_SUMMARY.txt": (9, "STEP 2B COMPLETE : YES"),
    "STEP2C_SUMMARY.txt": (11, "STEP 2C COMPLETE : YES"),
}
HR_FINGERPRINT = "cd697d35dbc5eb11"
HEADLINES = {
    "STEP0_SUMMARY.txt": [
        "VERDICT         : RANKING REVERSAL",
        "EDSR        -2.355 dB [-2.390, -2.319]",
        "SwinIR      -2.873 dB [-2.916, -2.829]",
        "kspace_rician_ALIGNED    +0.0010 [-0.0003, +0.0022]",
    ],
    "STEP1_SUMMARY.txt": [
        "OVERLAP : 1457/1916",
        "EDSR: +2.728 [+2.584,+2.877] | -0.602 [-0.664,-0.538] | +1.215 [+1.179,+1.253]",
        "SwinIR: +2.997 [+2.830,+3.164] | -0.900 [-0.977,-0.820] | +1.298 [+1.261,+1.335]",
    ],
    "STEP2A_SUMMARY.txt": [
        "BSRNet: 30.072 [29.961,30.183] | +0.200 [+0.131,+0.265]",
        "P4 pretraining: BSRGAN - ESRGAN: +8.731 [+8.624,+8.838]",
        "C1 capacity: SwinIR - SwinIR_S: +0.010 [-0.010,+0.029]",
    ],
    "STEP2B_SUMMARY.txt": [
        "figshare/bicubic: pairs=78, TP=49, FP=4, FN=2, TN=23",
        "ixi/kspace_rician_ALIGNED: pairs=78, TP=10, FP=24, FN=3, TN=41",
        "Model/cohort/kernel rows failing NRMSE or negative-G check: 61/78.",
    ],
    "STEP2C_SUMMARY.txt": [
        '"epochs":10',
        '"epochs":5',
        "HR → HR: Dice 0.6951 [0.6627,0.7262]",
        "Bicubic__kspace_rician_ALIGNED → Bicubic__kspace_rician_ALIGNED: Dice 0.6508 [0.6163,0.6846]",
    ],
}


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def main() -> int:
    failures = []
    for name, (n_cells, done) in EXPECT.items():
        path = ROOT / name
        if not path.exists():
            failures.append(f"{name}: file missing in {ROOT}")
            continue
        text = path.read_text(encoding="utf-8")
        flat = squash(text)
        results = re.findall(r"CELL (\d+) RESULT\s*:\s*(\w+)", text)
        bad = [c for c, r in results if r != "PASS"]
        if len(results) != n_cells or bad:
            failures.append(f"{name}: expected {n_cells} PASS cells, found {len(results)} (non-PASS: {bad})")
        if squash(done) not in flat:
            failures.append(f"{name}: completion line not found: {done!r}")
        if HR_FINGERPRINT not in text:
            failures.append(f"{name}: HR fingerprint {HR_FINGERPRINT} not found")
        for needle in HEADLINES[name]:
            if squash(needle) not in flat:
                failures.append(f"{name}: headline not found: {needle!r}")
        print(f"[{'ok' if not any(f.startswith(name) for f in failures) else 'FAIL'}] {name}: {len(results)} cells")
    if failures:
        print("\n".join(["", "FAILURES:"] + failures))
        return 1
    print("\n[PASS] All five Stage 1 summaries verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
