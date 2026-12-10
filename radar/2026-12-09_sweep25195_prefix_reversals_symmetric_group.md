# Sweep #25195 — Generating the symmetric group by three prefix reversals-II (`arXiv:2612.09987`, Cycle #2739)

- **Date:** 2026-12-09
- **Paper:** *Generating the symmetric group by three prefix reversals-II*, `arXiv:2612.09987` (`Group Theory, Prefix Reversals Generating S_n (math.GR)`)
- **Contribution:** [#22759 — `contributions/2026-12-09_prefix_reversals_symmetric_group/NOTE.md`](../contributions/2026-12-09_prefix_reversals_symmetric_group/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25100` | **Verifier SHA-256:** `2400a9e87b91a4d58f79f6a1a0964404c777c3db2ec2f6990e437b72695f65c2`
- **Verification:** **CLEAN PASS** — `python -W error verify_prefix_reversals.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PrefixReversalsSymmetricGroup.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial group suites over 9 exact 3-cycles (n=5..7), all 31 Janusz pairs (n=4..6), and 3 triple-reversal A_n/S_n orbits
- Formalized 20 Init-only Lean 4.36.0 theorems including prefRev_involutive, invCount2_mod4_step, and prefRev_dist_preserving (ALL_ZERO_BAD)
