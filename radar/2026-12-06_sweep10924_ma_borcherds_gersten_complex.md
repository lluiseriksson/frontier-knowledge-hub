# Sweep #10924 — Lattice Modular-Form Complex M_{p,Gamma}^bullet Approximating Gersten Complexes via Borcherds Lifts (`arXiv:2601.13643`, Cycle #927)

- **Date:** 2026-12-06
- **Paper:** *Borcherds products approximating Gersten complex*, `arXiv:2601.13643` (`Borcherds Products, Orthogonal Modular Varieties & Milnor K-Theory Gersten Complexes`)
- **Contribution:** [#10375 — `contributions/2026-12-06_ma_borcherds_gersten_complex/NOTE.md`](../contributions/2026-12-06_ma_borcherds_gersten_complex/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10954` | **Lemma ID:** `LEM-2026-12-06-333316286`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ma_borcherds_gersten_complex.py`, `-W error`, 206 exact U(+)U(+)(-E8) even-lattice Gram and Gersten-Borcherds bidegree checks, sha256 `5f9b06be0d3024f2fdb011b51287840e19b8bfef64806efd621abb923337fd77`) + Lean 4.36.0 (`MaBorcherdsGerstenComplex.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5f9b06be0d3024f2fdb011b51287840e19b8bfef64806efd621abb923337fd77`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Modular approximation to Gersten complex (Theorem thm: main intro): proves partial o partial = 0 on M_{p,Gamma}^bullet and functoriality into rational Milnor K-theory Gersten complexes.
- Higher Chow & Sreekantan (2,2)-cycles (Eqs. Borcherds to Chow intro, ind part intro): produces higher Chow classes via H^{p-m}(M_{p,Gamma}^bullet) -> CH^p(X, m)_Q and answers Sreekantan's (2,2)-cycle question.
