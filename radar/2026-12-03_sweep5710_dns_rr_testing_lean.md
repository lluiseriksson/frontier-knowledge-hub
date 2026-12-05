# Sweep #5710 — A Model-Guided Testing of Client-Side DNS Resource Record Handling: Constructive Lean 4 Universal DNS TTL Ordering Safety proving any cached record valid at elapsed age `elap <= ttl1` remains strictly fresh under any longer TTL `ttl1 < ttl2` with strictly greater remaining lifetime `ttl1 - elap < ttl2 - elap` (`arXiv:2612.06221`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Radowan Mahmud Redoy, Hyeonmin Lee, Yizhe Zhang, Wenxi Wang, Yixin Sun ([arXiv:2612.06221](https://arxiv.org/abs/2612.06221))
- **Contribution:** `contributions/2026-12-04_dns-rr-testing-lean` (#5534)
- **Verification:** Python `0/0/0` (`32386f5a5f2df6e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal DNS TTL Ordering Safety proving any cached record valid at elapsed age `elap <= ttl1` remains strictly fresh under any longer TTL `ttl1 < ttl2` with strictly greater remaining lifetime `ttl1 - elap < ttl2 - elap` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Client-Side DNS Resource-Record TTL Cache-Validity Monotonicity) (`0/0/0`):** exact arithmetic audit (`32386f5a5f2df6e6`).
