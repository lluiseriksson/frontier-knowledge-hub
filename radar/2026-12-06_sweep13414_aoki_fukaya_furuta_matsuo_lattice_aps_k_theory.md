# Sweep #13414 — Aoki-Fukaya-Furuta-Matsuo (arXiv:2503.23921): K-Theoretic APS & Mod-2 Indices of Lattice Dirac Operators (`arXiv:2503.23921`, Cycle #1192)

- **Date:** 2026-12-06
- **Paper:** *K-theoretic computation of the Atiyah(-Patodi)-Singer index of lattice Dirac operators*, `arXiv:2503.23921` (`math.KT`)
- **Contribution:** [#12526 — `contributions/2026-12-06_aoki_fukaya_furuta_matsuo_lattice_aps_k_theory/NOTE.md`](../contributions/2026-12-06_aoki_fukaya_furuta_matsuo_lattice_aps_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13444` | **Lemma ID:** `LEM-2026-12-06-333316551`
- **Verification:** **CLEAN PASS** — verify_aoki_fukaya_furuta_matsuo_lattice_aps_k_theory.py PASS 210/210 + AokiFukayaLatticeAPSK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `2fadc3835289eee0009125900ba10000f43d0fe256c1d707b40df54ed330365a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Implemented exact rational Hermitian Sylvester inertia over Q (no floats) confirming eta(H) evenness, eta(-H) = -eta(H), and integer spectral flow across finite Wilson lattice sizes L=3..7 with 0 < M < 2.
Checked domain-wall APS charge conservation Ind = Q - eta(-iD_{dT_-})/2 and two-flavor KO^0 determinant sign parity under (+/- lambda) charge conjugation.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving even-dimensional eta factorization eta(H) = 2(n_+ - N), index additivity across mass intervals, antisymmetry, and KO^0 mod-2 parity laws.
