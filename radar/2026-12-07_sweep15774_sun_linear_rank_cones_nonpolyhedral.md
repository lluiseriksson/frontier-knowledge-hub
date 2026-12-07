# Sweep #15774 — Non-Polyhedrality of Linear Rank Cones (N >= 20) (`arXiv:2612.07556`, Cycle #1327)

- **Date:** 2026-12-07
- **Paper:** *Linear Rank Cones Are Not Polyhedral*, `arXiv:2612.07556` (`cs.IT/math.CO`)
- **Contribution:** [#14752 — `contributions/2026-12-07_sun_linear_rank_cones_nonpolyhedral/NOTE.md`](../contributions/2026-12-07_sun_linear_rank_cones_nonpolyhedral/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15804` | **Lemma ID:** `LEM-2026-12-07-333316686`
- **Verification:** **CLEAN PASS** — 91/91 exact field-free cycle configuration, violation-count, and Fraction chain-bound checks pass (SHA-256 `a4b41c94aad437c40747eccf34049da786ea4bba0006385b7dd10f9ba1363d3d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Example ex:nine (D=9, T(j)=j+5, M(j)=2j, S={3,6}, P={3,4,5,6}, V=1) and Lemma lem:witness cycle configurations for mu=1..8.
- Verified v_x = v_M = v_S = v_cap = 0 and v_P = 1 across all mu=1..8, yielding (D,S,P,V) = (3(2^mu-1), mu, (D-1)/2, 1) over every field.
- Verified lem:parity (2P <= D+V), lem:chain (S <= D/2^L + LV for L=0..10), and unbounded-L separation for N >= 20.
