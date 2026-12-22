# Changelog

## v4.0.0 (December 2026)

Corrected and extended evaluation; supersedes all v3 results. See `ERRATA.md`.

- **Fixed:** 1.5-pixel sampling-grid offset in the k-space degradation; all k-space results regenerated on Figshare (Step 0).
- **Added:** registration test for every arm and cohort (shift < 0.05 px).
- **Changed:** unit of analysis is the patient (212 Figshare patients, 10,000 bootstrap resamples).
- **Changed:** Kaggle tumour classes removed from all claims after the overlap audit; IXI (150 subjects) added as independent replication (Step 1).
- **Added:** six checkpoints (RRDB-PSNR, BSRNet, BSRGAN, SwinIR-M real-SR PSNR and GAN, SwinIR-S) and 14 matched contrasts (Step 2A).
- **Added:** kernel × SNR sweep with a frozen two-parameter crossover model scored on held-out patients and IXI (Step 2B).
- **Added:** lesion-level fidelity, and segmentation and classification in three training regimes with 5 patient-grouped folds × 3 seeds (Step 2C).
- **Added:** SHA-256 pins for sources, checkpoints, folds and frozen fits; `scripts/verify_v4_summaries.py` and `scripts/verify_provenance.py`.
- **Changed:** `requirements.txt` pinned to the versions recorded by the runs.
- **Moved:** v3 notebook, tables and figures to `legacy/v3/` (superseded).
- **Withdrawn:** "dual-cohort", "leakage-controlled" (Kaggle), "42 runs", and the v3 classification claims.

## v3.0.2 and earlier

See the tags `v3.0.2`, `v3.0.1`, `v3.0.0`, `v1.0.1`, `v1.0.0`. Results of v3.x are superseded by v4.0.0.
