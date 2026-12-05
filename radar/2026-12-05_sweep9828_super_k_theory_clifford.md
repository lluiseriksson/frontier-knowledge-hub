# Sweep #9828 — Super K-Theory via Group Completion, Bott Periodicity & Pic(Mod(KO)) (`arXiv:2609.02407`, Cycle #721)

- **Date:** 2026-12-05
- **Paper:** *Super K-theory and group completion*, `arXiv:2609.02407` (`Super Algebraic K-Theory, Clifford Algebras & Chromatic / KO Spectra`)
- **Contribution:** [#9444 — `contributions/2026-12-05_super_k_theory_clifford/NOTE.md`](../contributions/2026-12-05_super_k_theory_clifford/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9858` | **Lemma ID:** `LEM-2026-12-05-333316080`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_super_k_theory_clifford.py`, `-W error`, 46 exact Clifford-period-8/BW-Picard/super-tensor checks, sha256 `2a777f038c0a0e2f1f79c8324407c6d98fc3adb1d917b418d1c58933d9da57e5`) + Lean 4.36.0 (`SuperKTheoryClifford.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `2a777f038c0a0e2f1f79c8324407c6d98fc3adb1d917b418d1c58933d9da57e5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Purely categorical graded `K`-theory (`Theorem B`): defines `k^{ABS}_A = cofib(k^{C_2}_{A otimes Cl_{-1}} -> k^{C_2}_A)` and `K^{gr}_A` on `Bim(sBan)_infty` via Smith ideals, without Fredholm operators or Kasparov cycles.
- Spectral ABS & Bott periodicity (`eq:ABSpectra`, `eq:Bottper`): proves the failure of `ABS` is strictly a `pi_0` phenomenon (`pi_i` iso for all `i > 0`) and `K^{gr}_{A otimes Cl_{p,q}} ~= Sigma^{p-q} K^{gr}_A`.
- Splitting of `Pic(Mod(KO))` (`Theorem C`): shows restricting `K^{gr}` to invertible fd semisimple superalgebras is a `pi_0, pi_1, pi_2` isomorphism splitting the bottom 3 Postnikov layers of `Pic(Mod(KO))`.
