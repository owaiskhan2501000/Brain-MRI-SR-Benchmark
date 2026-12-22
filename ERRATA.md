# Errata for v3.0.0 – v3.0.2

Release v4.0.0 supersedes all results of v3.0.0, v3.0.1 and v3.0.2.

## 1. k-space degradation was misaligned by 1.5 HR pixels

`degrade_kspace_rician()` in `SR_Master_Pipeline_v3.ipynb` cropped the centred spectrum without a phase term, so LR sample *m* sat at HR coordinate 4*m* and not at 4*m* + 1.5, the pixel-centre convention of bicubic resizing. Measured shift on 212 Figshare patients: +1.4991 px vertical, +1.5003 px horizontal. After the fix: +0.0010 px and −0.0010 px.

Effect on the k-space arm (Figshare, mean over 750 slices, head-mask PSNR):

| Method | v3 (as coded) | v4 (aligned) |
| :--- | ---: | ---: |
| Bicubic | 24.80 dB | 29.81 dB |
| EDSR | 22.85 dB | 27.47 dB |
| Waifu2x | 23.37 dB | 28.45 dB |
| SwinIR-M | 22.65 dB | 26.95 dB |
| ESRGAN | 17.65 dB | 18.68 dB |
| Real-ESRNet | 23.57 dB | 27.91 dB |
| Real-ESRGAN | 22.28 dB | 25.01 dB |

**Superseded:** every `kspace_rician` value in `master_cross_degradation_summary.csv`, `results/per_slice_metrics/*kspace*`, `results/factorial_stats/*kspace*`, `results/downstream_5fold/*kspace*`, `results/inset_mae/*kspace*`, and the corresponding figures. The Kaggle k-space arm was not regenerated.

The qualitative conclusion holds after the fix: bicubic-trained checkpoints still fall below bicubic interpolation in the aligned k-space arm.

## 2. The Kaggle collection is not an independent cohort

At a perceptual-hash Hamming distance of 6 or less (as stored or mirrored), 1,457 of 1,916 Kaggle slices have a candidate among the 3,064 Figshare slices: glioma 500 of 500, meningioma 455 of 499, pituitary 477 of 491, no-tumour 25 of 426 (control). Candidates were not adjudicated visually.

**Withdrawn:** the terms "dual-cohort" and "leakage-controlled" as applied to Kaggle, and every statement that a result holds "on both cohorts". The Kaggle no-tumour class is kept as a descriptive sensitivity set only.

## 3. Downstream classification claims

The v3 classification comparisons used one seed, slice-level statistics and a classifier retrained per degradation. **Withdrawn:** "Real-ESRGAN is the only learned model beating bicubic in classification" and "the SSIM leader trails bicubic in classification". v4 replaces them with patient-grouped folds, three seeds, pooled out-of-fold predictions and three training regimes.

## 4. Text corrections

- The blur arm is a 7 × 7 Gaussian (σ = 1.6) followed by an antialiased bicubic resize, not "blur then ×4 decimation".
- EDSR is the community re-implementation `eugenesiow/edsr-base`.
- Figshare slices have a 512 × 512 reconstruction matrix (three slices 256 × 256); "native resolution" is not claimed.
