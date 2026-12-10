# A solution to a problem of Burr and Erdos on perturbed sequences (`arXiv:2612.09355`)

- **Cycle:** `#2983` | **Contrib:** `#24128` | **Sweep:** `#26774`
- **Opportunity ID:** `OPP-2026-12-10-26679`
- **Domain:** `Number Theory & Additive Combinatorics (math.NT)`
- **Python Verifier (`-W error`):** [`verify_burr_erdos_perturbed.py`](./verify_burr_erdos_perturbed.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ff8d5cbb06afd78722e048d4bc7ee4450512d3bbd6958362b4b6ef976f7f4b7b`
- **Lean 4.36.0 Module:** [`BurrErdosPerturbedFS.lean`](./BurrErdosPerturbedFS.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact telescopic square-sum identity sum_{i<k} i^2 = (k-1)k(2k-1)/6 for Burr-Erdos perturbed sequence r_k - sum_{i<k} r_i, Brown gap-completeness FS(R) interval cover lem:gaps, and AP extension under finite sums lem:extend.

- Verified 3 exact integer/rational suites covering k=1..19 Burr-Erdos gap recurrences, Brown complete finite-sum sequences, and AP modular closure
- Formalized 20 Init-only Lean 4.36.0 theorems including sumSqBefore_formula, gap_interval_step_cover, and ap_residue_invariant (ALL_ZERO_BAD)
