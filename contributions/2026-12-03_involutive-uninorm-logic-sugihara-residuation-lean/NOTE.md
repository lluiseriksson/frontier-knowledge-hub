# Density Elimination for Involutive Uninorm Logic: Constructive Lean 4 Universal Infinite Sugihara Contraposition & Zero-Axiom [] 343-Triple S_7 Residuation Kernel

- **Original Paper:** SanMin Wang, [arXiv:2612.03715](https://arxiv.org/abs/2612.03715)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9fe538fcd5cc68b7`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_involutive_uninorm_logic_sugihara.py`](src/verify_involutive_uninorm_logic_sugihara.py), [`lean/InvolutiveUninormLogicSugihara.lean`](lean/InvolutiveUninormLogicSugihara.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

SanMin Wang ([arXiv:2612.03715](https://arxiv.org/abs/2612.03715), *Density Elimination for Involutive Uninorm Logic: A Revised Proof and Lean Formalization*) gives a revised density-elimination construction and Lean formalization for the hypersequent calculus of Involutive Uninorm Logic (IUL).

## Our Verified Contribution

1. **Universal Infinite Odd-Sugihara Involution, Commutativity, Idempotence & Contraposition + Zero-Axiom `[]` 343-Triple `S_7` Residuation Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively over the entire infinite odd Sugihara chain `Z` that `~(~x)=x`, `0*x=x`, `x*x=x`, `x*y=y*x`, and `(x -> y) = (~y -> ~x)`, and exhaustively kernel-verifies with **ZERO AXIOMS `[]`** all `7^3 = 343` associativity, monotonicity, and exact residuation equivalences `(x * y <= z <=> y <= x -> z)` on `S_7`!
2. **Exhaustive 343-Triple `S_7` Involutive Uninorm Semantics Audit (Python `0/0/0`):** confirms all 343 residuation and associativity triples, 49 contraposition pairs, and IUL reflexivity `x -> x >= 0`.
