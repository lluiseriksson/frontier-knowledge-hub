# Sweep #18141 — Imry-Ma Rounding Length eps^(-4/3) & Free-Energy Fluctuations in Planar Random-Bond Potts (`arXiv:2612.07742`, Cycle #1469)

- **Date:** 2026-12-08
- **Paper:** *The rounding length of the planar random-bond Potts model*, `arXiv:2612.07742` (`math.PR`)
- **Contribution:** [#16969 — `contributions/2026-12-08_random_bond_potts_rounding_length/NOTE.md`](../contributions/2026-12-08_random_bond_potts_rounding_length/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18171` | **Lemma ID:** `LEM-2026-12-08-333316828`
- **Verification:** **CLEAN PASS** — exact Q 4-vertex FK partition sum, wiring component bound & single-edge odds verifier (SHA-256 `73a20c4bf3eecbc135af3615c7bb74ceb7a79fdee2ce6bf85bce237fc992af39`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- For planar FK random-cluster models at q > 4 with random activities sqrt(q) exp(eps U_e), wired-free central gap threshold scales as log xi_a(eps) ~ eps^(-4/3), matching crossing and variance scales.
- Exact wiring inequality (1 - |d_v D|) log q <= F_D <= 0, domain-monotone gap d_D, and single-edge odds law d(u) = (r_w - r_f) e^{eps u}/((1+r_f e^{eps u})(1+r_w e^{eps u})) verified exactly on finite FK lattices.
- Below xi_a, centered F_R/(eps sqrt|E_R|) -> N(0, sigma^2 Delta_*^2) and gap decreases by sigma^2 Delta_* chi_q^bond eps^2, while planar self-duality enforces rho_eps(t) + rho_eps(-t) = 1.
