# Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance: Constructive Lean 4 Universal Failure-Provenance Trust Monotonicity proving that accumulating additional causal claim failures `p1 <= p2` monotonically reduces calibrated trust score `t0 - p2 <= t0 - p1`

- **Original Paper:** Anand Ramaswamy Jayshree, Ritvij Sharma, Ekansh Agrawal, Shanduojiao Jiang, [arXiv:2612.04824](https://arxiv.org/abs/2612.04824)
- **Date (UTC):** 2026-12-04T18:59:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87168e9d6a7f526b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_claim_trust_dag.py`](src/verify_claim_trust_dag.py), [`lean/ClaimTrustDag.lean`](lean/ClaimTrustDag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anand Ramaswamy Jayshree, Ritvij Sharma, Ekansh Agrawal, Shanduojiao Jiang ([arXiv:2612.04824](https://arxiv.org/abs/2612.04824), *Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance*) study Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance.

## Our Verified Contribution

1. **Universal Failure-Provenance Trust Monotonicity proving that accumulating additional causal claim failures `p1 <= p2` monotonically reduces calibrated trust score `t0 - p2 <= t0 - p1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Causal Claim-to-Trust Graph Failure-Provenance Trust Monotonicity) (Python `0/0/0`, `87168e9d6a7f526b`):** exact-Q/integer verification.
