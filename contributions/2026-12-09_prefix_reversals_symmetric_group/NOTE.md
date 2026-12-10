# Generating the symmetric group by three prefix reversals-II (`arXiv:2612.09987`)

- **Cycle:** `#2739` | **Contrib:** `#22759` | **Sweep:** `#25195`
- **Opportunity ID:** `OPP-2026-12-09-25100`
- **Domain:** `Group Theory, Prefix Reversals Generating S_n (math.GR)`
- **Python Verifier (`-W error`):** [`verify_prefix_reversals.py`](./verify_prefix_reversals.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2400a9e87b91a4d58f79f6a1a0964404c777c3db2ec2f6990e437b72695f65c2`
- **Lean 4.36.0 Module:** [`lean/PrefixReversalsSymmetricGroup.lean`](./lean/PrefixReversalsSymmetricGroup.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 9 commutator 3-cycles w(u)=(r_u sigma)^2 (r_u sigma^-1)^2, Janusz gcd(b-a,n)=1 criterion over 31 pairs, and A_n/S_n parity dichotomy.

- Verified 3 exact combinatorial group suites over 9 exact 3-cycles (n=5..7), all 31 Janusz pairs (n=4..6), and 3 triple-reversal A_n/S_n orbits
- Formalized 20 Init-only Lean 4.36.0 theorems including prefRev_involutive, invCount2_mod4_step, and prefRev_dist_preserving (ALL_ZERO_BAD)
