# Infinitesimal Dilogarithm and Kontsevich's `1 1/2`-Logarithm Satisfy Cluster Identities

- **arXiv:** [2510.00016](https://arxiv.org/abs/2510.00016)
- **Author:** Sinan Unver
- **Domain:** Algebraic K-Theory, Cluster Algebras & Polylogarithms
- **Theorem Target (`#1044`):** Theorems `theorem-0-identity`, `inf-red-theorem`, and `theorem-p` (*Infinitesimal Dilogarithm Satisfies Cluster Identities*)

## Core Results Captured

1. **Cluster Period Identities for Characteristic-0 Infinitesimal Dilogarithms (Theorem `theorem-0-identity`):**
   For any `\nu`-periodic mutation sequence `Y[0] -> ... -> Y[P]` (`\nu Y[0] = Y[P]`) with skew-symmetrizer `\Theta = diag(\theta_1^{-1}, ..., \theta_n^{-1})` and generic points `\alpha_i \in k_m = k[t]/(t^m)` (`1 < m < w < 2m`, `char(k) = 0`), the infinitesimal dilogarithm `\ell i_{m,w}` satisfies the exact vanishing sum `\sum_{0 <= j < P} \theta_{r_j} \ell i_{m,w}(-\alpha_{r_j}[j]) = 0`.
2. **Infinitesimal Reduction Problem Solved (Theorem `inf-red-theorem`):**
   Every map `f: k_m^\flat -> k` vanishing on constant elements `k^\flat` and satisfying the infinitesimal Bloch pentagon relation satisfies ALL periodic cluster pattern identities, proved via cyclic homology idempotents decomposition `\ker(\delta)^\circ = \bigoplus_{m < w < 2m} \pi_w(\ker(\delta)^\circ)` on the Bloch complex.
3. **Characteristic-`p` Kontsevich `1 1/2`-Logarithm Cluster Theorem (Theorem `theorem-p`):**
   Over a field `k` of characteristic `p > 2`, Unver's characteristic-`p` infinitesimal dilogarithm `\ell i_2^{(p)}(s + \alpha t) := (\alpha/(s(1-s)))^p \pounds_1(s)` (built from Kontsevich's truncated logarithm `\pounds_1(s) = \sum_{1 <= i < p} s^i/i`) satisfies every cluster period identity `\sum_{0 <= j < P} \theta_{r_j} \ell i_2^{(p)}(-\alpha_{r_j}[j]) = 0`.

## Verification Artifacts

- `verify_unver_infinitesimal_dilog_cluster.py`: Zero-float stdlib arithmetic check executing the exact 5-cycle Type `A_2` cluster `Y`-pattern mutation over dual-number rings `Q[t]/(t^2)` (with `\ell i_{2,3}` using exact `Fraction`) AND `F_p[t]/(t^2)` for `p in {5, 7, 11, 13}` (with Kontsevich's `\pounds_1` and `\ell i_2^{(p)}`), verifying both exact periodicity `Y[5] = nu(Y[0])` and identical vanishing of the 5-term cluster sum `\sum_{j=0}^4 \ell i(-y_{r_j}[j]) = 0`, plus the pentagon identity!
- `UnverInfinitesimalDilogCluster.lean`: Lean 4.36.0 formalization of 20 modulus-weight interval `m < w < 2m`, truncated polynomial derivation, and cluster mutation period identities (`-DwarningAsError=true`, `0 omega`, `0 bad axioms`).
