# Sweep #12414 — Bouis (arXiv:2507.16501): Mixed-Characteristic Motivic Weibel Vanishing & PBF (`arXiv:2507.16501`, Cycle #1082)

- **Date:** 2026-12-06
- **Paper:** *Weibel vanishing and the projective bundle formula for mixed characteristic motivic cohomology*, `arXiv:2507.16501` (`math.AG`)
- **Contribution:** [#11618 — `contributions/2026-12-06_bouis_weibel_motivic_projective_bundle/NOTE.md`](../contributions/2026-12-06_bouis_weibel_motivic_projective_bundle/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12444` | **Lemma ID:** `LEM-2026-12-06-333316441`
- **Verification:** **CLEAN PASS** — 195 zero-float exact-Q/Z checks pass (SHA-256 `417636aa1a19c707107d3903084b8e68b98076aee43ee6671e133a4bc30c9bd0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact projective bundle weight-shift arithmetic 2*(i-j)+2*j = 2*i and active-summand count min(i+1, r) with zero-float exact Q/Z checks.
Verified AHSS Weibel vanishing index alignment: negative K_{-n}(X) for n > d places all weight-i terms at j = i + n > i + d.
Verified regular blowup Euler conservation chi(Bl_Y(X)) - chi(E) = chi(X) - chi(Y) and 20 zero-Classical.choice Lean 4.36.0 theorems.
