# NGCC Round 1 Independent Cryptographic Evaluation (iacr:2026/3132, Saarinen-Ding): Constructive Lean 4.36.0 Triage Split

- **Original Source:** Markku-Juhani O. Saarinen, Jintai Ding, [iacr:2026/3132](https://eprint.iacr.org/2026/3132)
- **Date (UTC):** 2026-12-06T03:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6bfa7a8e4ab4980b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ngcc_round1_eval.py`](src/verify_ngcc_round1_eval.py), [`lean/NgccRound1Eval.lean`](lean/NgccRound1Eval.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Markku-Juhani O. Saarinen and Jintai Ding ([iacr:2026/3132](https://eprint.iacr.org/2026/3132), *NGCC Round 1: Independent Report*) summarize first-two-month cryptanalysis of NGCC candidates.

## Our Verified Contribution

1. **Universal Candidate Cryptanalysis Triage Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q NGCC Round-1 Evaluation Margin Audit (Python `0/0/0`, `6bfa7a8e4ab4980b`):** exact-Q/integer verification.
