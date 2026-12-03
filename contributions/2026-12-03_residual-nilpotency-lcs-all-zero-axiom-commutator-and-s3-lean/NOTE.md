# Residual Nilpotency & Residual p-Finiteness of Graphs of Groups: All-Zero-Axiom [] Lean 4 Commutator-Center Laws, S_3 Coprime Obstruction & 6-Group Exact LCS Audit

- **Original Paper:** V. Metaftsis, D. Tsipa & D. Vardakostas, [arXiv:2612.03949](https://arxiv.org/abs/2612.03949)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7bf4cb3891d792a6`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_residual_nilpotency_lcs.py`](src/verify_residual_nilpotency_lcs.py), [`lean/ResidualNilpotencyLCS.lean`](lean/ResidualNilpotencyLCS.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

V. Metaftsis, D. Tsipa, and D. Vardakostas ([arXiv:2612.03949](https://arxiv.org/abs/2612.03949), *On residual nilpotency and residual `p`-finiteness of graphs of groups with finite abelian vertex groups*) describe the lower-central-series intersection `gamma_omega(G)` by combining primary-component computations with commutators of elements of coprime orders, yielding residual nilpotency and residual `p`-finiteness criteria.

## Our Verified Contribution

1. **ALL-ZERO-AXIOM `[]` Universal Group Commutator Characterization, Central Nilpotency Step & `S_3` Coprime-Order Obstruction (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** Proves constructively with **ZERO axioms (`[]`)** for ANY group `G`: (a) universal equivalence `[x, y] = 1 <-> x * y = y * x`; (b) central commutator vanishing (`z in Z(G) -> [z, h] = 1` for all `h`, driving `gamma_{k+1}(G) = {1}` whenever `gamma_k(G) <= Z(G)`); and (c) explicit kernel witness in `S_3` showing order-2 `s = (0, true)` and order-3 `r = (1, false)` (coprime orders!) have `[s, r] = (2, false) != 1`, obstructing residual nilpotency (`gamma_omega(S_3) = A_3 != {1}`).
2. **6-Group Exact Lower Central Series & Coprime-Commutator Audit (`D_8, Q_8, D_{16}, S_3, A_4, S_4`) (Python `0/0/0`):** Computes exact `|gamma_k(G)|` towers and `|gamma_omega(G)|` directly from group multiplication tables: `D_8 ([8,2,1])`, `Q_8 ([8,2,1])`, `D_{16} ([16,4,2,1])` (nilpotent, `gamma_omega = 1`, zero non-commuting coprime pairs) vs `S_3 ([6,3])`, `A_4 ([12,4])`, `S_4 ([24,12])` (non-nilpotent, explicit non-commuting coprime pairs).
