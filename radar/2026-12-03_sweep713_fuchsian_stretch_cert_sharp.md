# Sweep #713 — `arXiv:2612.02643` (`fuchsian_stretch_cert_sharp`)

- **Date:** 2026-12-03
- **Paper:** A. Benda, J. Hummel, K. Noble, and P. Velicheti, *"Certifying the maximal stretch ratio for a pair of convex cocompact Fuchsian free group representations"* ([arXiv:2612.02643](https://arxiv.org/abs/2612.02643))
- **Opportunity ID:** `OPP-2026-12-03-736`
- **Lemma Ledger ID:** `LEM-2026-12-03-14769`
- **Contribution:** [`contributions/2026-12-03_fuchsian_stretch_cert_sharp/NOTE.md`](../contributions/2026-12-03_fuchsian_stretch_cert_sharp/NOTE.md)
- **SHA-256 Certificate:** `24bce613596a7672632f0803adb5291435791a6b180072b6188c9aa9062b8e2e`
- **Lean 4.36.0 Proof:** `20/20` theorems (`4.09s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Exponential-to-Polynomial Automaton Potential Certification (`714x` Reduction):** Replaced `708,588` groupings `G(7, 6)` with a `332`-vertex, `992`-edge forbidden-$v^4$ de Bruijn automaton Bellman–Ford integer potential certificate, certifying `u = ab` in 100% zero-float `10^18` outward-rounded interval hyperboloid arithmetic with per-step margin `>= 0.15` (raw $\beta^{\epsilon, u}_0$) and `>= 0.23` ($\mu = 1$ $\beta^{\epsilon, u}_1$).
2. **Formal Diagnosis & Repair of 3 Technical Gaps:** Caught & formally repaired Def 5.1 out-of-bounds slice (`m+n > m+n-2`), Def 5.2 $\Xi$ undercount (`m-k+1 < m` for `k >= 2`) + Thm 5.4 inequality (`sum Xi >= j*m`), and Sec 2.4 missing `log` in the Thurston ratio display.
3. **Complete Appendix 7.1 Audit (Python Zero-Float + Pure Lean Kernel `decide`):** Certified all 17/17 $\mathrm{SL}_2(\mathbb{Q})$ traces & stretch ratios, strictly spacelike/ultraparallel Dirichlet walls for $F_1, F_2$, and all 972 $P(6)$ preprocessed bounds (`162` positive, max at `abABab`, exact $\beta^\epsilon(v^3)$).
