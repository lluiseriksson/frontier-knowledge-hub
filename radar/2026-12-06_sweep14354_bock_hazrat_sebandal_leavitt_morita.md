# Sweep #14354 — Bock-Hazrat-Sebandal (arXiv:2409.19677): Morita Theory of Finite Reps of Leavitt Path Algebras (`arXiv:2409.19677`, Cycle #1242)

- **Date:** 2026-12-06
- **Paper:** *Morita theory of finite representations of Leavitt path algebras*, `arXiv:2409.19677` (`math.KT`)
- **Contribution:** [#13411 — `contributions/2026-12-06_bock_hazrat_sebandal_leavitt_morita/NOTE.md`](../contributions/2026-12-06_bock_hazrat_sebandal_leavitt_morita/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14384` | **Lemma ID:** `LEM-2026-12-06-333316601`
- **Verification:** **CLEAN PASS** — verify_bock_hazrat_sebandal_leavitt_morita.py PASS 39/39 + BockHazratSebandalLeavitt.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `dec0612a01ae6b20377892d2386f6fa9c3a0d4a573c359a84dfca4d7882db7c0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact separation of E (sink) and F (self-loop) via det(I - x A_E^T) = 1 vs 1 - x over Z[x, x^{-1}], showing K_0^{gr} distinguishes finite representation behavior where M_E == M_F fails.
Checked shift-commutativity of one-step unfolding on rose R_2, C_2, 3-cycle-sink, and funnel-loop graphs, plus closed walk length invariance on cycles C_1..C_6.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for Z-shift action laws, unfolding commutativity, shift separation, cycle period modularity, and characteristic determinant identities.
