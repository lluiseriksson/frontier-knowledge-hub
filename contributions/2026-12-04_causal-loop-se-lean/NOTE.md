# A Causal Loop Diagram supporting tool to bridge System Thinking and Software Engineering: Constructive Lean 4 Universal system-dynamics polarity closure proving composing any two signed causal edges `s1, s2 ∈ {-1, +1}` yields a well-defined loop polarity `s1 * s2 ∈ {-1, +1}` with `(s1 * s2) * (s1 * s2) = 1` on `Int`

- **Original Paper:** Thiago Felippe Neitzke Lahass, Júlia de Souza Borges, Amanda B. Apolinário, Paulo Sérgio dos Santos Júnior, Monalessa P. Barcellos, [arXiv:2612.01884](https://arxiv.org/abs/2612.01884)
- **Date (UTC):** 2026-12-04T09:44:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17b6e6851cce9d9f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_causal_loop_se.py`](src/verify_causal_loop_se.py), [`lean/CausalLoopSe.lean`](lean/CausalLoopSe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thiago Felippe Neitzke Lahass, Júlia de Souza Borges, Amanda B. Apolinário, Paulo Sérgio dos Santos Júnior, Monalessa P. Barcellos ([arXiv:2612.01884](https://arxiv.org/abs/2612.01884), *A Causal Loop Diagram supporting tool to bridge System Thinking and Software Engineering*) study A Causal Loop Diagram supporting tool to bridge System Thinking and Software Engineering.

## Our Verified Contribution

1. **Universal system-dynamics polarity closure proving composing any two signed causal edges `s1, s2 ∈ {-1, +1}` yields a well-defined loop polarity `s1 * s2 ∈ {-1, +1}` with `(s1 * s2) * (s1 * s2) = 1` on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Software-Engineering Causal-Loop Diagram Signed Feedback-Polarity Algebra) (Python `0/0/0`, `17b6e6851cce9d9f`):** exact-Q/integer verification.
