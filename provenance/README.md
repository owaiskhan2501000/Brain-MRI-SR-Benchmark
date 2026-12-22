# Provenance

Every run wrote its outputs to one folder per step. This repository ships the tables, summaries, receipts and hash lists of those folders, unedited. `DRIVE_TO_REPO_MAP.csv` lists, for each shipped file, its path in the run folder, its path here, its size and its SHA-256.

```bash
python scripts/verify_provenance.py     # from the repository root; standard library only
```

The script checks every shipped file against the map and against the checksum inventory that the run itself wrote (`SHA256SUMS_step*.csv`), each run summary against its `FINAL_RECEIPT.json`, and the fold file, the IXI subject selection and the Step 2B frozen fit against the pins quoted in the top-level README.

## Where the run folders went

| Run folder | In this repository |
| :--- | :--- |
| `step*/STEP*_SUMMARY.txt` | `summaries/` |
| `step*/tables/` | `tables/step0/` … `tables/step2c/` |
| `step1_overlap_ixi/ixi/`, `audit/` (tables only) | `tables/step1/ixi/`, `tables/step1/audit/` |
| `step*/sources/`, `FINAL_RECEIPT.json`, `RUN_STATUS.json`, chunk manifests, `audit/` of Steps 2B and 2C | `provenance/step0/` … `provenance/step2c/`, same sub-paths |
| `step*/SHA256SUMS.csv` | `provenance/SHA256SUMS_step1.csv`, `_step2a.csv`, `_step2b.csv`, `_step2c.csv` (Step 0 wrote none) |
| `step1_overlap_ixi/sources/SOURCE_PINS.json`, `ixi/COHORT_LOCK.json` | `provenance/SOURCE_PINS.json`, `provenance/COHORT_LOCK.json` |
| `step0_kspace_fix/tables/checkpoint_provenance.csv` | `provenance/checkpoint_provenance_step0.csv` |
| `step2c_lesion_and_task/checkpoint_hashes.csv`, `sr_chunks_manifest.csv` | `provenance/checkpoint_hashes.csv`, `provenance/sr_chunks_manifest.csv` |
| `step2c_lesion_and_task/sources/folds.csv`, `folds.sha256.json` | `provenance/folds.csv`, `provenance/folds.sha256.json` |
| `step2b_snr_crossover/sources/FROZEN_PREDICTION.json`, `tables/frozen_calibration.json` | `provenance/frozen_fit/` |
| `step2c_lesion_and_task/final_models_manifest.csv` | `tables/step2c/final_models_manifest.csv` |

The `path` column of each `SHA256SUMS_step*.csv` is relative to the run folder of that step, not to this repository. Use `DRIVE_TO_REPO_MAP.csv` to translate.

## Where to find

| Item | File |
| :--- | :--- |
| Per-file SHA-256 of the 1,916 Kaggle files that were used | `step1/sources/kaggle_manifest_sources_sha256.csv` |
| File list of all 3,064 Figshare slices; SHA-256 of the 750 HR slices | `step1/sources/figshare_full_3064_filelist.csv`, `step1/sources/figshare_sample_hr_sha256.csv` |
| IXI archive file list (581 volumes); the 150 selected volumes with SHA-256, shape, voxel size and NIfTI header | `step1/sources/IXI_T1_full_archive_filelist.csv`, `tables/step1/ixi/selected_volume_headers_sha256.json` |
| IXI subject selection, written before any selected image was opened | `tables/step1/ixi/selected_150_before_scoring.csv` (its SHA-256 is the `selection_sha256` in `SOURCE_PINS.json`) |
| SHA-256 of the 12 SR checkpoints; of the two ImageNet encoder weight files | `checkpoint_hashes.csv`; `step2c/sources/task_imagenet_weight_pins.json` |
| Prespecified policies of Steps 2B and 2C | `step2b/sources/PRESPECIFIED_POLICY.json`, `step2c/sources/PRESPECIFIED_POLICY.json`, `step2c/sources/TASK_SIGNATURE.json` |
| Calibration and held-out split of Step 2B, sealed before scoring | `step2b/sources/SELECTION_SEALED.json` |
| Tumour-mask alignment per slice | `step2c/sources/mask_alignment.csv` |
| Package versions | `step*/sources/environment.json`, `environment_sessions.json`, `pip_freeze*.txt` |

## Not shipped

| Run files | Why |
| :--- | :--- |
| Datasets and their archives (Figshare zips, IXI archive, Kaggle images), HR, LR and SR images, SR PNG archives | Size and licence. None of the datasets is redistributed. Their hashes are in the files above. |
| SR checkpoints, ImageNet weights, the 210 trained task models (about 14 GiB) | Size. Hashes are in `checkpoint_hashes.csv`, `step2c/sources/task_imagenet_weight_pins.json` and `tables/step2c/final_models_manifest.csv`. |
| `step2c_lesion_and_task/results/` (2,852 files), `fidelity_chunks/` (78), `mask_chunks/` (30) | Resumable per-fold and per-condition units. Their rows are in `tables/step2c/Table6_per_slice_long.csv` (103,500), `classifier_per_slice_probabilities_long.csv` (207,000) and `Table5_per_slice_long.csv` (351,000); the mask records are summarised in `step2c/sources/mask_alignment.csv` (750). |
| `regression/` folders, `logs/`, draft figures | Regression-gate work files, shell logs and drafts. The gate results are printed in the summaries; the final figures are in `figures/`. |
| Four Step 0 input files | Identical to files under `legacy/v3/` (listed in the map). |
| Upstream READMEs of the pinned ESRGAN and SwinIR repositories | Third-party files; the pinned commits are in `step2a/sources/SOURCE_PINS.json`. |

All of these are available from the corresponding author on request.

## Notes

- Some files contain absolute Google Drive folder paths of the runs (`/content/drive/MyDrive/...`). They are left as written so that the hashes stay valid.
- `tables/step2b/` holds four pairs of identical files under two names (`Table4.csv` and `Table_4_prediction_validation.csv`, `calibration_fit.csv` and `calibration_B_G.csv`, `predicted_crossovers.csv` and `calibration_predicted_crossovers.csv`, `SUMMARY.txt` and `ANALYSIS_SUMMARY.txt`). The run wrote both; both are kept.
- The notebooks in `notebooks/` are the notebooks as run, with their printed outputs. Two things were removed from the notebook files: the Jupyter widget state of three of them, so that they render on GitHub, and the Colab account field in the cell metadata. No cell source or output was changed.
