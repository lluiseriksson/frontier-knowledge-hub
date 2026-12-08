# Zero-sum triples in {+-1,...,+-m} \ {+-b}: the case 3 | b (`arXiv:2612.11127`)

- **Cycle:** `#1902` | **Contrib:** `#18413` | **Sweep:** `#19909`
- **Opportunity ID:** `OPP-2026-12-08-19939`
- **Domain:** `Additive Combinatorics & Zero-Sum Partitions (math.CO)`
- **Python Verifier (`-W error`):** [`verify_zerosum_triples_modular.py`](./verify_zerosum_triples_modular.py) — `CHECKS=56`, `OVERALL: ALL PASS`, `CERT_SHA256=b63401ca59c40d7dc030846290bd015bf9a2c85b5e05afcd34151f538819e8d7`
- **Lean 4.36.0 Module:** [`lean/ZerosumTriplesModular.lean`](./lean/ZerosumTriplesModular.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Resolves Lemma B(m,b) when 3 | b for all m == 1 (mod 3), m >= 10 via mod-3 affine run transfers, completing zero-sum triple partitions up to the three small exceptions {(4,1),(4,3),(7,1)}.

- Verified exact mod-3 divisibility 3 | (2m-2) <=> m == 1 (mod 3), brute-force impossibility of (4,1), constructive partitions for (7,3), (7,6), (10,3), (10,6), (10,9), and transfer shifts
- Formalized 20 Init-only Lean 4.36.0 theorems for 2*(3k+1)-2 = 3*(2k), homogeneous & shifted mod-3 zero-sum transfer invariance, and explicit small partitions (ALL_ZERO_BAD)
