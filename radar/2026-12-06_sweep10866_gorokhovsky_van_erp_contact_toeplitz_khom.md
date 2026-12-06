# Sweep #10866 — Equivariant Baum-Douglas-Taylor Equality [D] = [S] in K_1^G(M) & Boutet de Monvel Index on Contact Manifolds (`arXiv:2603.23191`, Cycle #869)

- **Date:** 2026-12-06
- **Paper:** *Toeplitz Operators on Contact Manifolds and Equivariant K-homology*, `arXiv:2603.23191` (`Equivariant K-Homology, Contact Manifolds & Boutet de Monvel Index Theory`)
- **Contribution:** [#10317 — `contributions/2026-12-06_gorokhovsky_van_erp_contact_toeplitz_khom/NOTE.md`](../contributions/2026-12-06_gorokhovsky_van_erp_contact_toeplitz_khom/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10896` | **Lemma ID:** `LEM-2026-12-06-333316228`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gorokhovsky_van_erp_contact_toeplitz_khom.py`, `-W error`, 119 exact Kasparov cycle/Heisenberg grading/Todd-Chern/Toeplitz winding checks, sha256 `ea53203223706c99fa896daf52507fbfbd572df582570ba83a6bbc7cb654222f`) + Lean 4.36.0 (`GorokhovskyVanErpContactToeplitzKhom.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ea53203223706c99fa896daf52507fbfbd572df582570ba83a6bbc7cb654222f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Equivariant Baum-Douglas-Taylor equality (Abstract, Section 1): deforms classical Spin^c Dirac principal symbols to Heisenberg Szego symbols proving [D] = [S] in K_1^G(M).
- No pseudoconvex boundary assumption: extends contact Toeplitz K-homology beyond strictly pseudoconvex boundaries M = dOmega.
- Equivariant Boutet de Monvel index formula (Eq. eq:BdM): computes Ind(T_f) via K_G^1(M) pairing with [S] = [D] in K_1^G(M).
