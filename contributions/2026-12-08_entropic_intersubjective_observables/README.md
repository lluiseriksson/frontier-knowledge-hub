# Cycle #2000 — Entropic Derivation of Quantum Composition & Spectrality (`arXiv:2612.11629`)

- **Paper:** Hayato Arai, Koki Ono, Shun Umekawa, *Entropic Derivations of Composition Rule, Spectrality, and Quantum Theory from Intersubjective Observables*, [`arXiv:2612.11629`](https://arxiv.org/abs/2612.11629) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_entropic_intersubjective_observables.py`](./verify_entropic_intersubjective_observables.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, 0 sorry, 0 bad axioms): [`lean/EntropicIntersubjectiveObservables.lean`](./lean/EntropicIntersubjectiveObservables.lean)

## Verified Core Results
1. **Observational Entropy Gap & Consistency Duality (`eq:intro-consistency`, `eq:pio-entropy-bound`):** For GPT system dimension $N \ge 2$ and maximally mixed state $\omega$, $0 \le \mathbf{S}_{\mathrm{obs}}(\rho) \le \log_2 N$ and $R(\rho\|\omega) = \log_2 N - \mathbf{S}_{\mathrm{obs}}(\rho) \ge 0$, saturating $R(\omega\|\omega) = 0$ on $\omega$ and $R(\psi\|\omega) = \log_2 N$ on sharp pure states.
2. **GPT Effect Interval Complement & Tensor Product Additivity (`eq:intro-composition`):** Order-unit interval $[0,u]_E = \{e \in E : u - e \in E\}$ satisfies involutive duality $u - (u - e) = e$, while product dimensions satisfy $\log_2(N_A N_B) = \log_2 N_A + \log_2 N_B$ for bipartite composition cones.
