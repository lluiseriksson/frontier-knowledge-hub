# Sweep #24253 — Stable Leadership and Coups in Political Networks (`arXiv:2612.10120`, Cycle #2687)

- **Date:** 2026-12-09
- **Paper:** *Stable Leadership and Coups in Political Networks*, `arXiv:2612.10120` (`Theoretical Economics & Social Networks, Coup Stability (econ.TH, physics.soc-ph)`)
- **Contribution:** [#21922 — `contributions/2026-12-09_political_network_coup_stability/NOTE.md`](../contributions/2026-12-09_political_network_coup_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24158` | **Verifier SHA-256:** `44a1de5db489ff1c50f658974ee4abe54d09f077b231d4f6f65c0875e2be5699`
- **Verification:** **CLEAN PASS** — `python -W error verify_political_network_coup_stability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PoliticalNetworkCoupStability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact shortest-path network coup-stability suites (6-node perturbed cycle, 7-node median tree, and exact 1-link distance shortcut)
- Formalized 20 Init-only Lean 4.36.0 theorems including onelink_nonincreasing, coup_stable_iff_mu_pos, and exclusive_neighbor_cap (ALL_ZERO_BAD)
