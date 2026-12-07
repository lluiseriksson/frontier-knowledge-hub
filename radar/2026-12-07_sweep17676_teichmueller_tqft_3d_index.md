# Sweep #17676 — Teichmuller TQFT Version of the 3D-Index (`arXiv:2612.07573`, Cycle #1449)

- **Date:** 2026-12-07
- **Paper:** *Teichmuller TQFT version of the 3D-index*, `arXiv:2612.07573` (`math.GT / math.QA`)
- **Contribution:** [#16529 — `contributions/2026-12-07_teichmueller_tqft_3d_index/NOTE.md`](../contributions/2026-12-07_teichmueller_tqft_3d_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17706` | **Lemma ID:** `LEM-2026-12-07-333316808`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact symplectic pairing, 4_1 gluing & q^2-index verifier (SHA-256 `a917f37c224918fb5a023b5d44d4309335fcacb225e8964e2a4bed9e8671c59e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed one face-type (FT) and two edge-type (ET1 ZxZ, ET2 TxT) Teichmuller TQFTs extending Garoufalidis-Kashaev to angled quantum dilogarithms on R x Z.
Identified ET1 invariant with (-q)^{Omega(mu,lambda)/pi} I_{3D}(ddot{mu}, ddot{lambda}; q^2) (DGG 3D-index) and ET2 with GK's meromorphic 3D-index.
Decomposed the FT partition function over H^1(M;Z) as sum_{h in H^1} F^{ET1}_{X,theta_h} for strict balanced triangulations with H_2(M;Z)=0.
