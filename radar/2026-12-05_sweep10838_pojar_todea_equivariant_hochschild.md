# Sweep #10838 — Equivariant HH_Gamma^n(A, M) ~= Ext_{(A,Gamma)^e, kGamma}^n(A, M) & Non-Trivial Outer Derivations of kG (`arXiv:2605.10733`, Cycle #841)

- **Date:** 2026-12-05
- **Paper:** *Equivariant Hochschild cohomology of group algebras and relative Ext*, `arXiv:2605.10733` (`Equivariant Hochschild Cohomology of Group Algebras & Relative Ext`)
- **Contribution:** [#10289 — `contributions/2026-12-05_pojar_todea_equivariant_hochschild/NOTE.md`](../contributions/2026-12-05_pojar_todea_equivariant_hochschild/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10868` | **Lemma ID:** `LEM-2026-12-05-333316200`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_pojar_todea_equivariant_hochschild.py`, `-W error`, 223 exact skew-enveloping/derivation-cocycle/separability checks, sha256 `7025e6803bba682c39f1c7876be3634d1197e100860dbaaa4641806819d3ac08`) + Lean 4.36.0 (`PojarTodeaEquivariantHochschild.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7025e6803bba682c39f1c7876be3634d1197e100860dbaaa4641806819d3ac08`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Equivariant outer derivations (Theorem thm11, Proposition prop33): H^1_{Gamma_x}(C_G(x), k) embeds into HH^1_{Gamma_x}(kG), nontrivial at C_{Gamma,G}(p)-good elements.
- Relative Ext characterization (Theorem thm12): HH_Gamma^n(A, M) ~= Ext_{(A,Gamma)^e, kGamma}^n(A, M) over any field k.
- Maschke comparison: agrees with bicomplex equivariant Hochschild cohomology H_Gamma^n(A, M) whenever kGamma is separable.
