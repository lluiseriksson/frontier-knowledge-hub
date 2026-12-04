# StandIn: Restoring Position and Attention Mass in Training-Free Visual Token Pruning: Constructive Lean 4 Universal attention-mass restoration proving transferring `mPrun <= M` pruned-token mass into a StandIn anchor preserves exact total attention mass `(M - mPrun) + mPrun = M`

- **Original Paper:** Xia Guo, Huilong Pi, [arXiv:2612.00844](https://arxiv.org/abs/2612.00844)
- **Date (UTC):** 2026-12-04T12:05:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`666b6fedbdd0eb3d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_standin_attn_mass.py`](src/verify_standin_attn_mass.py), [`lean/StandinAttnMass.lean`](lean/StandinAttnMass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xia Guo, Huilong Pi ([arXiv:2612.00844](https://arxiv.org/abs/2612.00844), *StandIn: Restoring Position and Attention Mass in Training-Free Visual Token Pruning*) study StandIn: Restoring Position and Attention Mass in Training-Free Visual Token Pruning.

## Our Verified Contribution

1. **Universal attention-mass restoration proving transferring `mPrun <= M` pruned-token mass into a StandIn anchor preserves exact total attention mass `(M - mPrun) + mPrun = M` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (StandIn Visual-Token Pruning Attention-Mass Conservation) (Python `0/0/0`, `666b6fedbdd0eb3d`):** exact-Q/integer verification.
