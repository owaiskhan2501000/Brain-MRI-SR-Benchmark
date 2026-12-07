# Degradation-Induced Ranking Reversal in Off-the-Shelf Brain MRI Super-Resolution

### A Dual-Cohort, Leakage-Controlled Evaluation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23447803.svg)](https://doi.org/10.5281/zenodo.23447803)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.13+](https://img.shields.io/badge/Python-3.13%2B-blue.svg)](https://www.python.org/)

This repository archives the reproducible notebook pipeline (`SR_Master_Pipeline_v3.ipynb`), deduplicated cohort manifests, deduplication reports, per-slice evaluation logs, 42-run summary table (`master_cross_degradation_summary.csv`), and manuscript figures for:

> **Mohammad Owais\*** and **Muhammad Owais**, *"Degradation-Induced Ranking Reversal in Off-the-Shelf Brain MRI Super-Resolution: A Dual-Cohort, Leakage-Controlled Evaluation,"* manuscript in preparation for submission to *Radiological Physics and Technology* (Springer Nature), 2026.
>
> \*Department of Computer Science, Abbottabad University of Science and Technology, Abbottabad, Pakistan (`owaiskhan2501000@gmail.com`)  
> Faculty of Systems Design, Tokyo Metropolitan University, Tokyo, Japan (`owaiskhana635@gmail.com`)

---

## Overview

Pretrained single-image super-resolution (SISR) networks developed on natural photographs are frequently applied to brain magnetic resonance imaging (MRI) without fine-tuning, yet benchmark studies often evaluate them solely under antialiased bicubic downsampling and random slice splits.

This benchmark evaluates **seven frozen 4× SISR methods** across **two public 2D brain tumor MRI cohorts** and **three degradation regimes** (`2 × 3 × 7 = 42` experimental runs):

- **Dual Cohorts & Leakage Guard**
  - **Kaggle Composite Archive (`kaggle_primary` in CSVs; `n = 1,916` clean slices, 4 classes):** Pre-sampling SHA-256 + 64-bit DCT pHash deduplication removed 84 exact duplicates (28 SHA-256, 56 exact pHash; 0 corrupt). Pairwise Hamming distance (≤ 6) Union-Find clustering merged 405 near-duplicate pairs into **1,584 disjoint clusters** (`cluster_id`).
  - **Figshare Cheng Clinical Source Cohort (`external_val` in CSVs; `n = 750` balanced T1-CE slices, 3 classes):** Native 512×512 MATLAB HDF5 slices (13 exact pHash duplicates removed from 3,064 raw slices) spanning **212 documented clinical patients** (`PID`, 652 pHash clusters). *(Note: Because the Kaggle archive includes JPEG-converted slices originating from Cheng et al., the two cohorts share partial source overlap and are not treated as statistically independent.)*
- **Three 4× LR Degradation Regimes (synthesized once per cohort as lossless PNGs)**
  1. `bicubic` — Antialiased 4× bicubic downsampling (Pillow `Image.BICUBIC`).
  2. `kspace_rician` — Centered 2D FFT 1/4 × 1/4 k-space truncation (Gibbs ringing) + complex Gaussian noise (`σ = 5.0`) followed by magnitude reconstruction (Rician noise).
  3. `blur_rician` — Isotropic Gaussian PSF smoothing (`σ = 1.6`), 4× spatial decimation, and Rician noise (`σ = 5.0`).
- **Seven Frozen 4× SISR Methods:** Bicubic interpolation, EDSR (`1.518M`), Waifu2x (`0.552M`), SwinIR-M (`11.900M`), ESRGAN (`16.698M`), Real-ESRNet (`16.698M`), and Real-ESRGAN (`16.698M`).
- **Evaluation Protocol:** Foreground head-mask `PSNR_mask` and `SSIM_mask` (4-pixel border crop), full-frame `LPIPS` (AlexNet), paired checkpoint contrasts (`ΔPSNR` + 95% bootstrap CIs & Wilcoxon signed-rank tests), dynamic 96×96 ROI residual MAE maps, zero-leakage 5-fold `StratifiedGroupKFold` ResNet-18 classification (Accuracy & Macro-F1), and CUDA-synchronized NVIDIA Tesla T4 latencies.

---

## Key Empirical Findings

| Dimension | Key Result (Kaggle Composite / Figshare Cheng) |
| :--- | :--- |
| **Metric-Dependent Ranking Reversal** | Under `bicubic`, SwinIR-M leads (`31.72 / 33.80 dB` PSNR). Under `kspace_rician` and `blur_rician`, SwinIR-M falls below EDSR (`-0.20` to `-0.29 dB`) and bicubic-pretrained ESRGAN fails severely (`16.64–21.46 dB`; `43.33–60.65%` accuracy). |
| **Checkpoint Factor Hierarchy** | Pretraining-degradation alignment (`ESRGAN − Real-ESRGAN`: `8.36 dB` / `9.18 dB` sign-flip swing) and loss objective (`Real-ESRNet − Real-ESRGAN`: `+1.28` to `+3.77 dB`) govern fidelity far more strongly than CNN-vs-Transformer backbone choice (`SwinIR-M − EDSR`: `+0.16–0.21 dB` on bicubic, reversing to `-0.20` to `-0.29 dB` under noise at `21.2×` higher GPU latency). |
| **Fidelity vs. Downstream Utility Split** | Across all four realistic runs, blind-L1 **Real-ESRNet** leads `SSIM_mask` (`0.697–0.818`) yet trails plain bicubic in classification (`72.84–79.07%`), whereas blind-GAN **Real-ESRGAN** achieves the highest mean downstream accuracy among learned models (`81.67–90.26%`, lowest cross-fold SD). |

---

## Repository Structure

```text
Brain-MRI-SR-Benchmark/
├── SR_Master_Pipeline_v3.ipynb            # End-to-end Google Colab pipeline (v3)
├── master_cross_degradation_summary.csv   # Complete 42-run summary table
├── data_manifests/                        # Clean manifests (cluster_id / PID) & deduplication reports
├── results/
│   ├── per_slice_metrics/                 # All 6 per-image metric CSVs (Kaggle & Figshare)
│   ├── factorial_stats/                   # Paired ΔPSNR, 95% bootstrap CIs & Wilcoxon tests
│   ├── downstream_5fold/                  # Zero-leakage 5-fold ResNet-18 Accuracy & Macro-F1 logs
│   ├── inset_mae/                         # Dynamic 96×96 ROI residual MAE logs
│   └── table7_complexity_runtime.csv      # Parameter counts & CUDA-synchronized Tesla T4 latency
├── figures/                               # Manuscript figures (300 DPI)
├── scripts/
│   └── verify_v3_summary.py               # Quick integrity verifier for the 42-run master CSV
├── CITATION.cff                           # Machine-readable citation metadata (v3.0.1)
├── requirements.txt                       # Python dependencies
└── LICENSE                                # MIT License
```

*(Note: The original single-dataset bicubic v1.0.1 release remains permanently preserved under Git tag `v1.0.1`.)*

---

## Datasets

Both datasets are publicly available and de-identified (not redistributed in this repository):
1. **Kaggle Brain Tumor MRI Dataset** (Nickparvar, 2021): https://doi.org/10.34740/KAGGLE/DSV/2645886
2. **Figshare Brain Tumor Dataset** (Cheng et al., 2015): https://figshare.com/articles/dataset/brain_tumor_dataset/1512427

---

## Verification & Reproduction

To verify the archived 42-run master summary table locally:
```bash
python scripts/verify_v3_summary.py
```

To reproduce all 42 runs from scratch, open `SR_Master_Pipeline_v3.ipynb` in Google Colab (NVIDIA Tesla T4, Python `3.13.16`, PyTorch `2.14.1+cu130`), point the dataset paths to your local copies of the two public datasets, and execute all cells sequentially (`seed = 42`).

---

## Citation

```bibtex
@misc{owais2026zenodo,
  author       = {Owais, Mohammad and Owais, Muhammad},
  title        = {{Brain-MRI-SR-Benchmark}: Multi-degradation, leakage-controlled evaluation pipeline for off-the-shelf brain {MRI} super-resolution},
  howpublished = {Zenodo},
  year         = {2026},
  doi          = {10.5281/zenodo.23447803}
}
```

## License

Released under the [MIT License](LICENSE).

## Note on Table 7 (complexity and latency)

`results/table7_complexity_runtime.csv` archives the GPU-profiled models (EDSR, ESRGAN, Real-ESRNet, Real-ESRGAN, SwinIR-M) timed with `torch.cuda.synchronize()` (10 warm-up + 50 passes, Tesla T4). Bicubic (no learned parameters) and Waifu2x (external `nunif` CLI, two sequential 2x passes) are not part of that GPU harness. Waifu2x UpConv-7 has 0.552 M parameters (counted from the released `upconv_7/photo` weights), and its end-to-end CLI wall-clock cost in the Kaggle run was about 52 ms/image over 1,916 slices, including file I/O.
