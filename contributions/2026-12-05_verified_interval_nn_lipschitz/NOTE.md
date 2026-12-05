# Interval-Based Neural Network Verification in Isabelle/HOL (`arXiv:2611.37975`)

- **Paper:** Achim D. Brucker and Amy Stell (University of Exeter), *Interval-based Verification of Neural Networks: Formally Verified!* (`arXiv:2611.37975`).
- **Core Formalization & Soundness Architecture:**
  1. **Three-Axiom Soundness Triad for Interval Neural Networks (`sec:inclusion-isotonicity`, `sec:lipschitz`, `interval_predict_correct`):**
     Compositional locales prove three properties inductively from activation functions ($\mathrm{ReLU}$, sigmoid, $\tanh$, softmax) through dense layers to feedforward sequential networks:
     - *Interval extension:* $f_I([x, x]) = [f(x), f(x)]$ across layers (`predict_interval_extension`),
     - *Inclusion isotonicity:* $X \subseteq Y \implies \mathrm{predict}_I(N, X) \subseteq \mathrm{predict}_I(N, Y)$,
     - *Compositional Lipschitz constant:* $L \le \prod_{\ell=1}^n (\|\omega_\ell\| \cdot L_{\varphi_\ell})$ (with $1$-Lipschitz ReLU).
  2. **Linear Refinement Convergence Guarantee (`sec:convergence`):**
     For any valid cover $X = \bigcup_{\ell=1}^N X_\ell$ ($\bigcup_\ell \mathrm{predict}_I(N, X_\ell) \subseteq \mathrm{predict}_I(N, X)$), uniform subdivision bounds over-approximation excess width cleanly by $w(E) \le 2L \cdot w(X) / N$.
  3. **Trusted-Core Decoupling & ACAS Xu Benchmark (`sec:code-gen`, `sec:import-intervals`, `sec:results`):**
     External Haskell (`export_code`) computes interval splits with fast arithmetic (`IEEE754`), while `import_intervals` + `check_intervals` re-check full domain coverage and output bounds $\varphi_1$–$\varphi_4$ directly inside Isabelle/HOL via `eval` (`63/86` ACAS Xu network-property targets $\implies 126$ machine-checked proofs across $45$ 6×50 ReLU networks).
- **Artifacts:**
  - Exact rational interval/Lipschitz verifier: `verify_verified_interval_nn_lipschitz.py`
  - Zero-axiom Lean 4 formalization: `VerifiedIntervalNnLipschitz.lean`
