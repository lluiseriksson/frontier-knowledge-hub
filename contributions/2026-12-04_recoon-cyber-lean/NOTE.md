# RECOON - Research Environment for Cyber Offensive Operations on Networks: Constructive Lean 4 Universal Network-Containment Lower Bound proving bounding compromised hosts `comp <= cap <= tot` (`comp + clean = tot`) guarantees at least `tot - cap <= clean` uncompromised hosts remain isolated

- **Original Paper:** Rui Fernandes, Nuno Lopes, Joaquim Gonçalves, John Cosgrove, [arXiv:2612.05992](https://arxiv.org/abs/2612.05992)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1682257a993d33a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_recoon_cyber.py`](src/verify_recoon_cyber.py), [`lean/RecoonCyber.lean`](lean/RecoonCyber.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rui Fernandes, Nuno Lopes, Joaquim Gonçalves, John Cosgrove ([arXiv:2612.05992](https://arxiv.org/abs/2612.05992), *RECOON - Research Environment for Cyber Offensive Operations on Networks*) study RECOON - Research Environment for Cyber Offensive Operations on Networks.

## Our Verified Contribution

1. **Universal Network-Containment Lower Bound proving bounding compromised hosts `comp <= cap <= tot` (`comp + clean = tot`) guarantees at least `tot - cap <= clean` uncompromised hosts remain isolated (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RECOON Cyber-Offensive Network Host-Containment Conservation) (Python `0/0/0`, `1682257a993d33a1`):** exact-Q/integer verification.
