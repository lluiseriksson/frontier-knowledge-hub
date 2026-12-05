# Pegasus: Probabilistic Performance Guarantees for On-Demand Provisioning of Service Compositions: Constructive Lean 4 Universal 3-Service Composite-SLA Guarantee proving individual microservice miss probabilities `r1 + r2 + r3 <= rMax <= S` guarantee end-to-end compliance at least `S - rMax <= S - (r1 + r2 + r3)`

- **Original Paper:** Boris Sedlak, Milos Gravara, Victor Casamayor Pujol, Stefan Nastic, Schahram Dustdar, [arXiv:2612.06197](https://arxiv.org/abs/2612.06197)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b74603e731de2c1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pegasus_svc_sla.py`](src/verify_pegasus_svc_sla.py), [`lean/PegasusSvcSla.lean`](lean/PegasusSvcSla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Boris Sedlak, Milos Gravara, Victor Casamayor Pujol, Stefan Nastic, Schahram Dustdar ([arXiv:2612.06197](https://arxiv.org/abs/2612.06197), *Pegasus: Probabilistic Performance Guarantees for On-Demand Provisioning of Service Compositions*) study Pegasus: Probabilistic Performance Guarantees for On-Demand Provisioning of Service Compositions.

## Our Verified Contribution

1. **Universal 3-Service Composite-SLA Guarantee proving individual microservice miss probabilities `r1 + r2 + r3 <= rMax <= S` guarantee end-to-end compliance at least `S - rMax <= S - (r1 + r2 + r3)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pegasus Service-Composition Probabilistic SLA Reliability Union Bound) (Python `0/0/0`, `b74603e731de2c1e`):** exact-Q/integer verification.
