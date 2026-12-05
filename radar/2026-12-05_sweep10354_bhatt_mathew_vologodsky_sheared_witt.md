# Sweep #10354 — Sheared Witt Vectors on Nilperfect Rings: Decompletion, Derived p-Completeness and fpqc Sheaf (`arXiv:2607.01178`, Cycle #802)

- **Date:** 2026-12-05
- **Paper:** *Sheared Witt vectors*, `arXiv:2607.01178` (`p-Adic Arithmetic Geometry, Witt Vectors & Dieudonne Theory`)
- **Contribution:** [#9892 — `contributions/2026-12-05_bhatt_mathew_vologodsky_sheared_witt/NOTE.md`](../contributions/2026-12-05_bhatt_mathew_vologodsky_sheared_witt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10384` | **Lemma ID:** `LEM-2026-12-05-333316161`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bhatt_mathew_vologodsky_sheared_witt.py`, `-W error`, 72 exact Witt-ghost/nilpotent-ideal/FV=p checks, sha256 `412d3d23574cc07b4a63efb4342afe0a5090574d942a0aa420063c02e28230dd`) + Lean 4.36.0 (`BhattMathewShearedWitt.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `412d3d23574cc07b4a63efb4342afe0a5090574d942a0aa420063c02e28230dd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Decompleted pullback definition: defines ^s W(R) = W(R) x_{W(R)/W_hat(R)} lim_F (W(R)/W_hat(R)) where W_hat(R) is F,V-stable.
- Derived vs classical p-completeness: proves ^s W(R) is derived p-complete while commuting with filtered colimits mod p^n (fixing the classical W(R)/p^n failure).
- fpqc sheaf & Dieudonne descent: establishes fpqc sheaf property on nilperfect rings, forming a basis for fpqc descent to all p-nilpotent rings.
