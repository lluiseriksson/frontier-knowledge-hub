# Sweep #10851 — Schatten-p Winding Integral Formula for Unitary Spectral Flow, Levinson's Theorem & Moving-Domain KK (`arXiv:2604.22451`, Cycle #854)

- **Date:** 2026-12-06
- **Paper:** *Analytic spectral flow formula for unitaries and Levinson's theorem*, `arXiv:2604.22451` (`Operator Algebras, Unitary Spectral Flow, Schatten Ideals & Scattering Theory`)
- **Contribution:** [#10302 — `contributions/2026-12-06_aclr_unitary_spectral_flow_levinson/NOTE.md`](../contributions/2026-12-06_aclr_unitary_spectral_flow_levinson/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10881` | **Lemma ID:** `LEM-2026-12-06-333316213`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_aclr_unitary_spectral_flow_levinson.py`, `-W error`, 290 exact Fourier-residue/Det_p/Cayley-involution checks, sha256 `24987cc435d0c59e7a52c42aea628017115e5c47d00881bca25ccfcbe23eb0ae`) + Lean 4.36.0 (`AclrUnitarySpectralFlowLevinson.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `24987cc435d0c59e7a52c42aea628017115e5c47d00881bca25ccfcbe23eb0ae`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Schatten-p winding & Det_p formulas (Theorems thm:cayley-spec-flow-formula, thm:spec-flow-formula-det): exact integral spectral flow for Id + L^p unitaries.
- General Levinson theorem (Theorem thm:sf_Levinson2): sf(S(.)) = -N - N_res in all dimensions with explicit potential counterterms and 2d/4d zero-energy resonance terms.
- Moving-Hilbert-space Kasparov modules (Theorem prop:KK-paths): Cayley transform characterizes KK(C, C_0(R)) ~= Z via paths in U_infty(H).
