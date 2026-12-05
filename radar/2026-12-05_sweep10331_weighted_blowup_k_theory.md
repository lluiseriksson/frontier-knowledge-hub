# Sweep #10331 — K-Theory of Weighted Blowups, Moduli Stack M_{1,2}-bar & Relative Tangent Lambda (`arXiv:2607.22918`, Cycle #779)

- **Date:** 2026-12-05
- **Paper:** *K-theory of weighted blowups*, `arXiv:2607.22918` (`Algebraic Stacks, Moduli of Curves & Equivariant K-Theory`)
- **Contribution:** [#9869 — `contributions/2026-12-05_weighted_blowup_k_theory/NOTE.md`](../contributions/2026-12-05_weighted_blowup_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10361` | **Lemma ID:** `LEM-2026-12-05-333316138`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_weighted_blowup_k_theory.py`, `-W error`, 55 exact Laurent-Euler/associativity/M12bar-ideal checks, sha256 `8718b3e336bc0b864a1a7be8cbef76da1cd72590f755a2e51ca8b0b9a5a8bfb0`) + Lean 4.36.0 (`WeightedBlowupKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `8718b3e336bc0b864a1a7be8cbef76da1cd72590f755a2e51ca8b0b9a5a8bfb0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Weighted blowup presentation (`thm: main theorem`): recovers K^0(Y_tilde) and its full ring multiplication from the weighted G_m-conormal Euler class.
- Moduli stack K-ring (`thm: K-theory M12bar`): gives explicit Z[u^{+-1}, s^{+-1}] presentation of K^0(M_{1,2}-bar).
- Group-equivariant operational K-theory: extends Anderson-Payne operational K-theory and excess intersection to general smooth affine algebraic groups.
