# Sweep #15287 — Absence of Higher Tree Scatterings in su(n) Field Theory (`arXiv:2605.26024`, Cycle #1285)

- **Date:** 2026-12-07
- **Paper:** *Field theory of su(n): the absence of non-zero scatterings*, `arXiv:2605.26024` (`math.QA`)
- **Contribution:** [#14289 — `contributions/2026-12-07_boffo_pulmann_ravas_sun_scattering/NOTE.md`](../contributions/2026-12-07_boffo_pulmann_ravas_sun_scattering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15317` | **Lemma ID:** `LEM-2026-12-07-333316644`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`220/220` exact checks, SHA-256 `636c23a8...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `636c23a8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked exact su(2) Chevalley-Eilenberg SDR identities d^2=0, dk+kd=id-epi, k^2=ke=pik=0, and k(e(a)^e(b))=0.
Verified partial-transfer m_3 C_infty shuffle identities, nontrivial witness m_3(e_1,e_2,e_1)=2e_2, and all sl(3) exterior power Weyl dimensions matching Table 1.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering antisymmetry, subspace I x I = 0 quartic block, shifted C_infty shuffles, and SU(3) Betti numbers.
