# A Model-Guided Testing of Client-Side DNS Resource Record Handling: Constructive Lean 4 Universal DNS TTL Ordering Safety proving any cached record valid at elapsed age `elap <= ttl1` remains strictly fresh under any longer TTL `ttl1 < ttl2` with strictly greater remaining lifetime `ttl1 - elap < ttl2 - elap`

- **Original Paper:** Radowan Mahmud Redoy, Hyeonmin Lee, Yizhe Zhang, Wenxi Wang, Yixin Sun, [arXiv:2612.06221](https://arxiv.org/abs/2612.06221)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`32386f5a5f2df6e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dns_rr_testing.py`](src/verify_dns_rr_testing.py), [`lean/DnsRrTesting.lean`](lean/DnsRrTesting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Radowan Mahmud Redoy, Hyeonmin Lee, Yizhe Zhang, Wenxi Wang, Yixin Sun ([arXiv:2612.06221](https://arxiv.org/abs/2612.06221), *A Model-Guided Testing of Client-Side DNS Resource Record Handling*) study A Model-Guided Testing of Client-Side DNS Resource Record Handling.

## Our Verified Contribution

1. **Universal DNS TTL Ordering Safety proving any cached record valid at elapsed age `elap <= ttl1` remains strictly fresh under any longer TTL `ttl1 < ttl2` with strictly greater remaining lifetime `ttl1 - elap < ttl2 - elap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Client-Side DNS Resource-Record TTL Cache-Validity Monotonicity) (Python `0/0/0`, `32386f5a5f2df6e6`):** exact-Q/integer verification.
