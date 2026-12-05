# Sweep #9271 — Interval-Based Neural Network Verification in Isabelle/HOL (`arXiv:2611.37975`, Cycle #618)

- **Date:** 2026-12-05
- **Paper:** *Interval-based Verification of Neural Networks: Formally Verified!*, `arXiv:2611.37975` (`Neural Network Verification, Interval Arithmetic & Isabelle/HOL`)
- **Contribution:** [#8937 — `contributions/2026-12-05_verified_interval_nn_lipschitz/NOTE.md`](../contributions/2026-12-05_verified_interval_nn_lipschitz/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9301` | **Lemma ID:** `LEM-2026-12-05-333315977`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 272 exact rational checks PASS (`INTERVAL_EXTENSION_ISOTONICITY_CHECKS`, `LIPSCHITZ_REFINEMENT_CHECKS`, `ACAS_XU_63OF86_126_PROOFS`); Lean 4.36.0 `VerifiedIntervalNnLipschitz.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `adbf17a5c081aabf1888033d4cc33dcf3bf4234232923ee1c16efc020b953f9b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Three-Axiom Soundness Triad (`sec:inclusion-isotonicity`, `sec:lipschitz`, `interval_predict_correct`):** Compositional ReLU/sigmoid/tanh/softmax dense-layer locales prove interval extension $f_I([x,x])=[f(x),f(x)]$, inclusion isotonicity $X\subseteq Y \implies \mathrm{predict}_I(N,X)\subseteq \mathrm{predict}_I(N,Y)$, and layer-product Lipschitz constant $L \le \prod_{\ell=1}^n (\|\omega_\ell\|\cdot L_{\varphi_\ell})$.
**Linear Refinement Convergence & Trusted-Core Decoupling (`sec:convergence`, `sec:import-intervals`, `sec:results`):** Uniform $N$-fold subdivision bounds excess over-approximation by $w(E)\le 2L\cdot w(X)/N$; Haskell `export_code` splits intervals externally while `import_intervals`/`check_intervals` verify coverage and $\varphi_1$–$\varphi_4$ inside Isabelle/HOL (`63/86` ACAS Xu targets, `126` machine-checked proofs across `45` 6x50 ReLU networks).
**Formal Verification:** Passed `272` exact rational checks (`CERT_SHA256=adbf17a5c081aabf1888033d4cc33dcf3bf4234232923ee1c16efc020b953f9b`) and compiled `VerifiedIntervalNnLipschitz.lean` with `THM_COUNT=20` and `BAD_AXIOMS=0` on `ovh-compute`.
