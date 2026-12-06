# Sweep #10920 — Quasi K-Amenability & Baum-Connes for Hecke Pairs with Equivariant Coarse Embeddings (`arXiv:2601.14682`, Cycle #923)

- **Date:** 2026-12-06
- **Paper:** *The K-theory of maximal and reduced Roe algebras for Hecke pairs with equivariant coarse embeddings*, `arXiv:2601.14682` (`Equivariant Roe Algebras, Hecke Pairs & Baum-Connes Conjecture`)
- **Contribution:** [#10371 — `contributions/2026-12-06_guo_wang_yao_hecke_roe_k/NOTE.md`](../contributions/2026-12-06_guo_wang_yao_hecke_roe_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10950` | **Lemma ID:** `LEM-2026-12-06-333316282`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_guo_wang_yao_hecke_roe_k.py`, `-W error`, 70 exact Hecke P^1(F_p) coset-index and SL_2(Z) semidirect-product checks, sha256 `964f59a6e3b059bd442e7916f50e3268dccaeb7601c0344df9fc751f5c068ada`) + Lean 4.36.0 (`GuoWangYaoHeckeRoeK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `964f59a6e3b059bd442e7916f50e3268dccaeb7601c0344df9fc751f5c068ada`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Quasi K-amenability for Hecke pairs (Theorem A): reduces via geometric cutting-and-pasting to commensurable subgroups, establishing maximal-to-reduced K-theory isomorphisms even under relative Property (T).
- Baum-Connes, Strong Novikov & Coarse BCC (Corollary B): extends coefficients-valued Baum-Connes, strong Novikov, and coarse Baum-Connes across Hecke pairs.
