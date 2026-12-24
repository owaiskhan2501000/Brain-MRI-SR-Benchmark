# Degradation-Induced Ranking Reversal in Off-the-Shelf Brain MRI Super-Resolution

### Sampling-Grid Alignment, Held-Out SNR Crossover Prediction, and Lesion-Level Task Impact

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25512778.svg)](https://doi.org/10.5281/zenodo.25512778)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.13+](https://img.shields.io/badge/Python-3.13%2B-blue.svg)](https://www.python.org/)

Code, run summaries, tables and figures for:

> **Mohammad Owais\*** and **Muhammad Owais**, *"Degradation-Induced Ranking Reversal in Off-the-Shelf Brain MRI Super-Resolution: Sampling-Grid Alignment, Held-Out SNR Crossover Prediction, and Lesion-Level Task Impact,"* submitted to *Discover Computer Vision* (Springer Nature), 2026.
>
> \*Department of Computer Science, Abbottabad University of Science and Technology, Abbottabad, Pakistan (`owaiskhan2501000@gmail.com`)
> Faculty of Systems Design, Tokyo Metropolitan University, Tokyo, Japan (`owaiskhana635@gmail.com`)

---

## ⚠️ v4.0.0 supersedes v3.x: read this first

Release v4.0.0 corrects three problems in v3.0.0–v3.0.2. If you used v3 numbers, please switch to v4.

| Problem in v3 | What it affected | Fix in v4 |
| :--- | :--- | :--- |
| **k-space arm misaligned by 1.5 px.** The centred Fourier crop sampled the LR image at HR coordinate 4m; bicubic-trained networks assume 4m + 1.5. | Every `kspace_rician` PSNR, SSIM and LPIPS value. Bicubic interpolation: 24.80 dB as coded, 29.81 dB aligned. | Phase term added to the k-space function; registration test added (mean shift < 0.05 px in every arm and cohort). All k-space results regenerated. |
| **"Dual-cohort" was not two cohorts.** 1,457 of the 1,916 Kaggle slices have a Figshare perceptual-hash candidate (tumour classes 96.1%, no-tumour control 5.9%). | Every "on both cohorts" claim; "leakage-controlled" on Kaggle. | Kaggle tumour classes removed from all claims. Figshare is the primary cohort (patient is the unit); IXI is the independent replication. |
| **Classifier claims rested on one seed and slice-level statistics.** | "Only learned model beating bicubic" and related statements. | 5 patient-grouped folds × 3 seeds, pooled out-of-fold predictions, patient-level bootstrap, three training regimes. |

The v3 files are kept under `legacy/v3/` and under their original tags for traceability. They are superseded and should not be cited for results. See [`ERRATA.md`](ERRATA.md).

---

## What v4 contains

| Step | Question | Design | Summary |
| :--- | :--- | :--- | :--- |
| 0 | Does the ranking reversal survive the alignment fix? | 750 Figshare slices, 212 patients, 7 methods, aligned k-space arm, 10,000 patient bootstraps | [`STEP0_SUMMARY.txt`](summaries/STEP0_SUMMARY.txt) |
| 1 | How much of Kaggle is Figshare? Does the result replicate on independent data? | Overlap audit against all 3,064 Figshare slices; IXI, 150 subjects, 300 slices, 3 arms | [`STEP1_SUMMARY.txt`](summaries/STEP1_SUMMARY.txt) |
| 2A | Which checkpoint factor moves fidelity? | 13 methods × 3 arms, 14 matched contrasts fixed before scoring | [`STEP2A_SUMMARY.txt`](summaries/STEP2A_SUMMARY.txt) |
| 2B | Can the crossover SNR be predicted? | 3 kernels × 7 noise levels × 13 methods; fit on 60 patients, frozen, scored on 152 held-out patients and 150 IXI subjects | [`STEP2B_SUMMARY.txt`](summaries/STEP2B_SUMMARY.txt) |
| 2C | What happens to the lesion and to downstream tasks? | Lesion-region fidelity; U-Net (ResNet-34, 10 epochs) and ResNet-18 (5 epochs) in three training regimes, 5 folds × 3 seeds | [`STEP2C_SUMMARY.txt`](summaries/STEP2C_SUMMARY.txt) |

All five steps were run on a single NVIDIA Tesla T4 (Google Colab); every cell of every step reports PASS.

## Key verified findings

All values are patient-level means with 95% bootstrap intervals (10,000 resamples) unless stated.

| Finding | Result |
| :--- | :--- |
| **The reversal survives alignment** (Figshare, 212 patients, head-mask PSNR minus bicubic interpolation) | EDSR: +2.994 dB [+2.926, +3.065] on clean bicubic inputs, −2.355 dB [−2.390, −2.319] in the aligned k-space arm at σ = 5 (median in-mask SNR 13.7). SwinIR-M: +3.158 dB [+3.079, +3.238] and −2.873 dB [−2.916, −2.829]. |
| **It replicates on IXI** (150 subjects) | EDSR: +2.728 dB and −0.602 dB [−0.664, −0.538]. SwinIR-M: +2.997 dB and −0.900 dB [−0.977, −0.820]. |
| **Pretraining-degradation contrasts change sign and loss contrasts do not; backbone depends on the pair** | All five matched pretraining contrasts reverse in the aligned k-space arm (for example BSRGAN − ESRGAN: −2.564 dB clean, +8.731 dB noisy). All four adversarial-vs-L1 contrasts are negative in every arm. Three of the four backbone contrasts are also negative in every arm, but SwinIR-M − EDSR changes sign: +0.163 dB (bicubic), −0.518 dB (aligned k-space), −0.299 dB (blur). The capacity contrast SwinIR-M − SwinIR-S is +0.010 dB [−0.010, +0.029] on clean inputs, −0.387 dB in the aligned k-space arm and −0.292 dB in the blur arm. |
| **Only one checkpoint beats interpolation in all three arms** | BSRNet: +0.299, +0.200 and +1.211 dB (bicubic, aligned k-space, blur). |
| **Crossovers are predictable within a cohort, not across cohorts** | A two-parameter error model (zero-noise error + noise gain) fitted on 60 patients classifies pairwise crossover events with accuracy 0.9231 / 0.8974 / 0.8718 on 152 held-out Figshare patients (bicubic / k-space / blur) and 0.6795 / 0.6538 / 0.6795 on IXI without recalibration. On IXI in the aligned k-space arm, the 0.6538 accuracy is below the 0.8333 obtained by always predicting "no crossover" (only 13 of 78 pairs cross): the transferred model finds 10 of those 13 but raises 24 false alarms. The other five cohort × kernel settings beat their majority-class baseline. 61 of 78 model × cohort × kernel cells fail the prespecified error criteria; the failures are reported, not hidden. |
| **Retraining recovers most of the task loss** | Segmentation Dice in the aligned k-space arm: 0.5927 (HR-trained model on interpolated LR) → 0.6508 [0.6163, 0.6846] (trained on interpolated LR); HR reference 0.6951 [0.6627, 0.7262]. Classification accuracy: 73.64% → 87.29% [83.02, 91.03]; HR reference 89.02% [84.95, 92.55]. |
| **Never use a bicubic-trained GAN on noisy MRI** | ESRGAN: −11.134 dB against interpolation in the aligned k-space arm; HR-trained segmentation Dice 0.0257 on its output. |

Limits: simulated degradation with one noise realisation; ×4 and 2-D only; one tumour source; frozen public checkpoints (matched contrasts are not controlled ablations); no clinical claim. The full list is in the paper.

---

## Repository structure

```text
Brain-MRI-SR-Benchmark/
├── README.md
├── ERRATA.md                         # what was wrong in v3 and what replaces it
├── CHANGELOG.md
├── CITATION.cff                      # v4.0.0
├── LICENSE
├── requirements.txt                  # versions recorded by the runs
├── notebooks/                        # as run on Colab, with their printed outputs
│   ├── Step0_kspace_alignment_fix.ipynb
│   ├── Step1_overlap_and_ixi.ipynb
│   ├── Step2A_checkpoint_grid.ipynb
│   ├── Step2B_snr_crossover.ipynb
│   └── Step2C_lesion_and_task.ipynb
├── summaries/                        # the five printed run summaries (every cell PASS)
├── tables/
│   ├── step0/                        # aligned k-space scores, patient-level tables, registration test, decision gate
│   ├── step1/                        # overlap audit (Table S1), sensitivity sets; ixi/ slice and subject scores; audit/ candidate links
│   ├── step2a/                       # Table 2 (13 methods), Table 3 (matched contrasts), per-slice grid
│   ├── step2b/                       # sweep scores, fits, crossovers, Table 4
│   └── step2c/                       # Table 5 (lesion level), Table 6 (tasks), classifier and McNemar tables, per-slice long tables
├── provenance/
│   ├── README.md                     # where each file sat in the run folders, and what is not shipped
│   ├── DRIVE_TO_REPO_MAP.csv         # run-folder path, repository path, size and SHA-256 of every shipped run file
│   ├── SOURCE_PINS.json              # pinned sources: commits, DOIs, archive, checkpoint and download SHA-256
│   ├── COHORT_LOCK.json              # IXI selection, slice, normalisation and crop rules
│   ├── checkpoint_hashes.csv         # SHA-256 of all 12 SR checkpoints
│   ├── checkpoint_provenance_step0.csv   # the six checkpoints carried over from v3, as loaded in Step 0
│   ├── sr_chunks_manifest.csv        # SHA-256 of the super-resolved PNG archives (archives not in the repository)
│   ├── folds.csv, folds.sha256.json  # 5 patient-grouped folds, fixed before training
│   ├── frozen_fit/                   # Step 2B sealed fit (FROZEN_PREDICTION.json) and frozen_calibration.json
│   ├── SHA256SUMS_step1.csv … _step2c.csv   # each run's own checksum inventory
│   └── step0/ … step2c/              # receipts, run status, prespecified policies, input hash lists, environment and pip freeze
├── figures/                          # Figs. 1–6 of the paper
├── scripts/
│   ├── verify_v4_summaries.py        # checks the five summaries and the headline numbers
│   └── verify_provenance.py          # checks every shipped run file against the runs' own SHA-256 inventories and the pins below
└── legacy/v3/                        # superseded v3.0.2 notebook, tables and figures
```

Not in the repository (size): super-resolved PNG archives, the 210 trained task-model weights (about 14 GiB), run logs and the per-fold resumable result files of Step 2C (their rows are in the per-slice long tables). They are available from the corresponding author on request. [`provenance/README.md`](provenance/README.md) lists what was left out and why.

## Pins

| Item | SHA-256 or identifier |
| :--- | :--- |
| Starting point | v3.0.2, commit `93decf68fbcb9b82f31003be9ba1f7d3d1ee98bc` |
| HR set fingerprint (750 Figshare slices) | `cd697d35dbc5eb11` |
| IXI T1 archive | `56bbe911fbe967f7d1b830a552995263bdba281e0a6eb78e62f1c38d88a946a9` |
| IXI subject selection | `3c64b3b6dfe2d18a06a5235bd83fb5cd6e2552df606053d9070b2455d2db3b87` |
| Step 2B frozen fit receipt | `7c4f28fd2b9faaacb3cb965dd36a5c636f7f1612bcfd940f422e6babb47c78be` |
| Step 2C pipeline | `86c2d3ace1a6bebc5376a64f4a00542b45100c8d167441ecb749131449ce8d5c` |
| Step 2C folds | `482f4aa35892c1bffc5d1e62f1068b1a9636fca81e7bfb8170ffde2880dc7f4a` |
| RRDB-PSNR | `f372b59f22929e1bc83fa58d78215c96f976de3b2eaeee736da1b348913da6cc` |
| BSRNet | `fa633d80ff4db5a546740ae8e3baebe925fc84d3c03e3e9002493acc5e88c3ec` |
| BSRGAN | `5d505a0766160921e0388d76e1ddf08cb114303990f9080432bf2b1c988b1c54` |
| SwinIR-M real-SR (PSNR) | `1fd8fed99684bd271db55563e4906d36459cf535446820053f7a1081d4781dc5` |
| SwinIR-M real-SR (GAN) | `b9afb61e65e04eb7f8aba5095d070bbe9af28df76acd0c9405aeb33b814bcfc6` |
| SwinIR-S | `09fad24e32ae62722e1a055efde9921328f4137981bab0a42a4a3a806306c58e` |
| Waifu2x (`nagadomi/nunif`) | commit `45abf5eaa5f5a31ebfc93b6e0e1d6c57ed4b64ed` (pinned fallback; numerical parity with Step 0 verified) |

The six checkpoints carried over from v3 (EDSR-base, Waifu2x UpConv-7, SwinIR-M classical, ESRGAN, Real-ESRNet, Real-ESRGAN) are pinned in `provenance/checkpoint_hashes.csv`.

## Datasets

None of the datasets is redistributed here.

1. **Figshare brain tumour dataset** (Cheng et al., 2015), primary cohort: https://doi.org/10.6084/m9.figshare.1512427
2. **IXI T1** (CC BY-SA 3.0), independent replication: https://brain-development.org/ixi-dataset/
3. **Kaggle Brain Tumor MRI Dataset** (Nickparvar, 2021), overlap audit and no-tumour sensitivity set only: https://doi.org/10.34740/KAGGLE/DSV/2645886

## Verify and reproduce

```bash
python scripts/verify_v4_summaries.py     # checks the five summaries; standard library only
python scripts/verify_provenance.py       # checks the shipped run files against the runs' SHA-256 inventories
```

To reproduce, run the notebooks in `notebooks/` in order (Step 0 → 1 → 2A → 2B → 2C) on a Colab Tesla T4 (Python 3.13.18, PyTorch 2.14.1+cu130). Each notebook starts with regression gates against the previous step and stops if they fail. The notebooks read the v3.0.2 code and manifests from the pinned commit `93decf68`, not from the current branch, and expect the outputs of the earlier steps in a Google Drive folder `BrainMRI_SR_Resubmission/` (the path is set in the first code cell). In our runs Step 0 took about 0.7 GPU-hours and the task training of Step 2C 6.35 GPU-hours; Steps 2B and 2C are resumable across Colab sessions.

## Citation

```bibtex
@misc{owais2026brainmrisr,
  author       = {Owais, Mohammad and Owais, Muhammad},
  title        = {{Brain-MRI-SR-Benchmark} v4.0.0: sampling-grid-aligned, patient-level evaluation of off-the-shelf brain {MRI} super-resolution},
  howpublished = {Zenodo},
  year         = {2026},
  doi          = {10.5281/zenodo.25512778}
}
```

`10.5281/zenodo.25512778` is the DOI of version v4.0.0, the release these results come from.

## Use of AI tools

An AI assistant (Viktor, viktor.com) was used in the audit of v3, the study design, the drafting of the analysis notebooks, the statistical analysis plan and the drafting of the manuscript. All experiments were executed by the authors, who verified the reported numbers and are responsible for the content. The full statement is in the paper's Declarations.

## License

Released under the [MIT License](LICENSE).
