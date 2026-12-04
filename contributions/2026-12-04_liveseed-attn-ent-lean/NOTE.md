# LiveSeed: Attention Entropy Knows Which Seeds to Keep: Constructive Lean 4 Universal Entropy-Guided Seed-Pruning Bound proving positive pruned seeds `nPruned >= 1` with `nKept + nPruned = nSeeds` enforces `nKept < nSeeds`

- **Original Paper:** Alex J. McDermott, Silpa Vadakkeeveetil Sreelatha, Anjan Dutta, Yi-Zhe Song, [arXiv:2612.00114](https://arxiv.org/abs/2612.00114)
- **Date (UTC):** 2026-12-04T12:06:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`705625d121a58c80`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_liveseed_attn_ent.py`](src/verify_liveseed_attn_ent.py), [`lean/LiveseedAttnEnt.lean`](lean/LiveseedAttnEnt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alex J. McDermott, Silpa Vadakkeeveetil Sreelatha, Anjan Dutta, Yi-Zhe Song ([arXiv:2612.00114](https://arxiv.org/abs/2612.00114), *LiveSeed: Attention Entropy Knows Which Seeds to Keep*) study LiveSeed: Attention Entropy Knows Which Seeds to Keep.

## Our Verified Contribution

1. **Universal Entropy-Guided Seed-Pruning Bound proving positive pruned seeds `nPruned >= 1` with `nKept + nPruned = nSeeds` enforces `nKept < nSeeds` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LiveSeed Attention-Entropy Seed-Pruning Compute Bound) (Python `0/0/0`, `705625d121a58c80`):** exact-Q/integer verification.
