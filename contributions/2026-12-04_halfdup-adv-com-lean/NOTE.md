# Tight Half-Duplex Communication Bounds with Adversary: Constructive Lean 4 Universal Half-Duplex Round Conservation proving Alice-send, Bob-send, and adversarial-collision rounds `rA + rB + rColl = rTot` satisfy `rA + rB <= rTot ∧ rTot - (rA + rB) = rColl`

- **Original Paper:** Mikhail Dektiarev, [arXiv:2612.04697](https://arxiv.org/abs/2612.04697)
- **Date (UTC):** 2026-12-04T18:58:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4b1d6cfe58353002`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_halfdup_adv_com.py`](src/verify_halfdup_adv_com.py), [`lean/HalfdupAdvCom.lean`](lean/HalfdupAdvCom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mikhail Dektiarev ([arXiv:2612.04697](https://arxiv.org/abs/2612.04697), *Tight Half-Duplex Communication Bounds with Adversary*) study Tight Half-Duplex Communication Bounds with Adversary.

## Our Verified Contribution

1. **Universal Half-Duplex Round Conservation proving Alice-send, Bob-send, and adversarial-collision rounds `rA + rB + rColl = rTot` satisfy `rA + rB <= rTot ∧ rTot - (rA + rB) = rColl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Half-Duplex Adversarial Communication Round-Partition Conservation) (Python `0/0/0`, `4b1d6cfe58353002`):** exact-Q/integer verification.
