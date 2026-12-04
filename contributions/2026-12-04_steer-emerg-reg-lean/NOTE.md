# Steering Policies with Emergent Registers: Constructive Lean 4 Universal ViT-register accounting proving appending `1 <= nReg` emergent register tokens to `nPatch` visual tokens strictly extends sequence length (`nPatch < nPatch + nReg`) by exact register count

- **Original Paper:** Bahri Batuhan Bilecen, Korrawe Karunratanakul, Vasileios Choutas, Thabo Beeler, Bernt Schiele, Jan Eric Lenssen, [arXiv:2612.01958](https://arxiv.org/abs/2612.01958)
- **Date (UTC):** 2026-12-04T09:44:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f62e2521fc0ee8a6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_steer_emerg_reg.py`](src/verify_steer_emerg_reg.py), [`lean/SteerEmergReg.lean`](lean/SteerEmergReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bahri Batuhan Bilecen, Korrawe Karunratanakul, Vasileios Choutas, Thabo Beeler, Bernt Schiele, Jan Eric Lenssen ([arXiv:2612.01958](https://arxiv.org/abs/2612.01958), *Steering Policies with Emergent Registers*) study Steering Policies with Emergent Registers.

## Our Verified Contribution

1. **Universal ViT-register accounting proving appending `1 <= nReg` emergent register tokens to `nPatch` visual tokens strictly extends sequence length (`nPatch < nPatch + nReg`) by exact register count (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Emergent-Register Policy-Steering Token-Sequence Accounting Law) (Python `0/0/0`, `f62e2521fc0ee8a6`):** exact-Q/integer verification.
