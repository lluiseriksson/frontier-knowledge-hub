# Activation Space Learning for Out-of-Distribution Detection

- **arXiv ID:** `2612.11303` (`cs.LG`)
- **Authors:** Lars Doorenbos, Juergen Gall
- **Paper:** *Activation Space Learning for Out-of-Distribution Detection*
- **Corpus Coordinates:** Batch 254 Milestone (`#1979`), `SW=19986`, `CN=18490`

## Summary of Verified Results

1. **Normalized Activation Vectors, Partition Ensemble Mean & OOD Separation (`sec/3_method.tex`):**
   Pure-`Fraction` verification confirms invariance of channel-weight normalization $\hat{\mathbf{f}}_{i,\ell,j}(x) = \frac{\mathbf{f}_{i,\ell,j}(x)}{\|\mathbf{w}_{i,\ell,j}\|_2 + \epsilon}$ under positive norm denominator margins $\epsilon > 0$, sharp convex envelope containment $\min_{j \in P} g_\theta(\mathbf{f}_i^j) \le \frac{1}{|P|}\sum_{j \in P} g_\theta(\mathbf{f}_i^j) \le \max_{j \in P} g_\theta(\mathbf{f}_i^j)$, complementary binary logistic calibration identity $\sigma(z) + \sigma(-z) = 1$ over rational logits, and monotone AUROC/FPR95 ranking margin bounds.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/ActivationSpaceOodDetection.lean` establishes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for strictly positive normalization denominators, partition mean convexity brackets, OOD score separability gaps, feature norm nonnegativity, and layer/partition index scaling.

## Verification

- Python (`python -W error verify_activation_space_ood_detection.py`): zero-float exact rational neural-activation & calibration verification.
- Lean 4.36.0 (`lean/ActivationSpaceOodDetection.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
