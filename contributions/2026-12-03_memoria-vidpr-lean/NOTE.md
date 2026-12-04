# Memoria: Memory-Augmented Test-Time Prompt Repair for Compositional Video Generation: Constructive Lean 4 Universal compositional-fidelity criterion proving under `cSat + cMiss = C`, zero omitted interacting elements (`cMiss = 0`) holds IFF the repaired prompt elicits all `C` compositional constraints (`cSat = C`)

- **Original Paper:** Hohei Chan, Mingxuan Zhu, Shiyuan Liu, Yuanxing Zhang, Mengchen Zhao, [arXiv:2612.01465](https://arxiv.org/abs/2612.01465)
- **Date (UTC):** 2026-12-04T07:16:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`49beb9d02f22ac0a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_memoria_vidpr.py`](src/verify_memoria_vidpr.py), [`lean/MemoriaVidpr.lean`](lean/MemoriaVidpr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hohei Chan, Mingxuan Zhu, Shiyuan Liu, Yuanxing Zhang, Mengchen Zhao ([arXiv:2612.01465](https://arxiv.org/abs/2612.01465), *Memoria: Memory-Augmented Test-Time Prompt Repair for Compositional Video Generation*) study Memoria: Memory-Augmented Test-Time Prompt Repair for Compositional Video Generation.

## Our Verified Contribution

1. **Universal compositional-fidelity criterion proving under `cSat + cMiss = C`, zero omitted interacting elements (`cMiss = 0`) holds IFF the repaired prompt elicits all `C` compositional constraints (`cSat = C`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Memoria Compositional Video-Prompt Full-Element Satisfaction Equivalence) (Python `0/0/0`, `49beb9d02f22ac0a`):** exact-Q/integer verification.
