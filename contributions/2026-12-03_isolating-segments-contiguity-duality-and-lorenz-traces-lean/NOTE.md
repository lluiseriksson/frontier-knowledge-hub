# Detecting Periodic Orbits & Lorenz-Like Chaos: Zero-Axiom Lean 4 prop:contig Time-Reversal Duality & Exact Lorenz 2^n / Golden-Mean Lucas Periodic-Orbit Trace Laws

- **Original Paper:** Marian Mrozek, Roman Srzednicki & Thomas Wanner, [arXiv:2612.02185](https://arxiv.org/abs/2612.02185)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2be4fb585e93fde6`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_isolating_blocks_chaos.py`](src/verify_isolating_blocks_chaos.py), [`lean/IsolatingSegmentsChaos.lean`](lean/IsolatingSegmentsChaos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marian Mrozek, Roman Srzednicki, and Thomas Wanner ([arXiv:2612.02185](https://arxiv.org/abs/2612.02185), *On detecting periodic orbits and Lorenz-like chaotic dynamics*) characterize contiguous isolating-block segments (`Proposition prop:contig`, `eq:c-d`, `eq:d-c`) to detect periodic orbits and Lorenz-like symbolic chaos without rigorous trajectory integration.

## Our Verified Contribution

1. **Zero-Axiom `prop:contig` Time-Reversal Duality & Exact Symbolic Periodic-Orbit Trace Laws (Lean 4):** Over ANY Kuratowski closure space `(X, clos)`, proves with **ZERO axioms (`[]`)** exact time-reversal duality `IsContig K C D <-> IsContig K (revSeg D) (revSeg C)` and self-contiguity `IsContig K C C`; AND proves constructively (`0 Classical.choice`) for ALL `n : Nat` the exact Lorenz full 2-shift periodic-orbit trace `Tr(A_L^{n+1}) = 2^{n+1}` AND the exact golden-mean subshift periodic-orbit trace `Tr(A_G^n) = L_n`!
2. **Finite Closure-Space Contiguity & Periodic-Orbit Trace Audit (Python `0/0/0`):** Audits `16` `prop:contig` duality pairs, a 4-cycle contiguous segment chain, and `28` exact Lorenz `2^n` & golden-mean Lucas trace checks.
