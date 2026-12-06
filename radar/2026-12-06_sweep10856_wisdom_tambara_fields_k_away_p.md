# Sweep #10856 — Away-From-p K-Theory K_i(F_bar)[1/p] ~= (Z/(q^j-1))^{n+1} & K_0 Nilpotent Splitting for C_{p^n}-Tambara Fields (`arXiv:2604.09954`, Cycle #859)

- **Date:** 2026-12-06
- **Paper:** *The K-theory of finite Tambara fields: away from p*, `arXiv:2604.09954` (`Equivariant Algebra, Tambara Functors, Algebraic K-Theory & Mackey Modules`)
- **Contribution:** [#10307 — `contributions/2026-12-06_wisdom_tambara_fields_k_away_p/NOTE.md`](../contributions/2026-12-06_wisdom_tambara_fields_k_away_p/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10886` | **Lemma ID:** `LEM-2026-12-06-333316218`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_wisdom_tambara_fields_k_away_p.py`, `-W error`, 836 exact subgroup-lattice/Hecke-nilpotence/Quillen-order checks, sha256 `76801346bbc4b7bd52d85350fe95c483c2deb5f839165e683e1dcf2b7e7db3de`) + Lean 4.36.0 (`WisdomTambaraFieldsKAwayP.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `76801346bbc4b7bd52d85350fe95c483c2deb5f839165e683e1dcf2b7e7db3de`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Complete away-from-p K-theory (Letter Theorem A): K_{2j-1}(F_bar)[1/p] ~= (Z/(q^j-1))^{n+1} and K_{2j}(F_bar)[1/p] = 0 for j >= 1.
- Nilpotent-extension K_0 splitting (Letter Theorem B): K_0(Q_bar) ~= K_0(Q)^{n+1} naturally for every F_p-algebra Q.
- Mixed p-torsion structure: notes nontrivial 3-torsion in K_1(F_3_bar) for G = C_3 beyond the away-from-p split pattern.
