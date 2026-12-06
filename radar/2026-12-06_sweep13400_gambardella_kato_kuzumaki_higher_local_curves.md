# Sweep #13400 — Gambardella (arXiv:2504.13100): Kato-Kuzumaki Properties over Higher Local Curves (`arXiv:2504.13100`, Cycle #1178)

- **Date:** 2026-12-06
- **Paper:** *Kato-Kuzumaki's properties for function fields over higher local fields*, `arXiv:2504.13100` (`math.NT`)
- **Contribution:** [#12512 — `contributions/2026-12-06_gambardella_kato_kuzumaki_higher_local_curves/NOTE.md`](../contributions/2026-12-06_gambardella_kato_kuzumaki_higher_local_curves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13430` | **Lemma ID:** `LEM-2026-12-06-333316537`
- **Verification:** **CLEAN PASS** — verify_gambardella_kato_kuzumaki_higher_local_curves.py PASS 136/136 + GambardellaKKHigherLocal.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `a2d654dcea20d627209de9a77f1142ae354af93ab156aff03f2e845de4a45553`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Computed exact bipartite reduction-graph cycle genera g(Gamma) = |E|-|V|+c and recursive Sha^{d+2} ranks r(C) across N-gon and nested d=1,2,3 strict normal crossings degenerations.
Verified Kato-Kuzumaki Chevalley-Warning degree-dimension hierarchies m <= m^{j+1} <= m^{d+1}, exact mod-1 higher reciprocity sums, and ramification multiplicity e*f = [L:K].
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving KK degree monotonicity, Euler graph genus formulas, recursive Sha step identities, and ramification tower associativity.
