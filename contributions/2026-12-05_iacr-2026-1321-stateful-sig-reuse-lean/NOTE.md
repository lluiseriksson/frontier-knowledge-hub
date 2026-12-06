# Signing It Twice: Mitigating State Reuse for Stateful Signatures (iacr:2026/1321, Duif-Meijer): Constructive Lean 4.36.0 Security Split

- **Original Source:** Niels Duif, Daan S. Meijer, [iacr:2026/1321](https://eprint.iacr.org/2026/1321)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87b75867b06d5967`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_stateful_sig_hedged.py`](src/verify_stateful_sig_hedged.py), [`lean/StatefulSigHedged.lean`](lean/StatefulSigHedged.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Niels Duif and Daan S. Meijer ([iacr:2026/1321](https://eprint.iacr.org/2026/1321), *Signing It Twice: Mitigating the Effects of State Reuse for Stateful Signatures*) hedge stateful hash signatures against state reuse.

## Our Verified Contribution

1. **Universal OTS-Chain State-Reuse Forgery Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Hedged Stateful Signature Margin Audit (Python `0/0/0`, `87b75867b06d5967`):** exact-Q/integer verification.
