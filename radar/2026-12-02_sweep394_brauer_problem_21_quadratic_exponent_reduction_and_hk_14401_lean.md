# Sweep #394 — Brauer's Problem 21 & Hethelyi-Kulshammer: OUR Quadratic Exponent Reduction O(3^m p^4 m^8)->O(3^m p^2 m^4 (log pm)^3) & Exact p>=14401 Threshold in Lean 4 (`arXiv:2612.02126`)

- **Date (UTC):** 2026-12-02T19:13:44Z
- **Original author(s):** Xiang Fan (Sun Yat-sen University) ([arXiv:2612.02126](https://arxiv.org/abs/2612.02126))
- **Contribution:** `contributions/2026-12-02_brauer-problem-21-quadratic-exponent-reduction-and-hk-14401-lean` (#376)
- **Verification:** Python `0/0/0` (`95e86df4a2cd60ae`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **OUR Unconditional Quadratic Exponent Reduction for `prop:fixed-prime` & `thm:p21`:** replaces Xiang Fan's `H_Fan = 2^45 p^4 (m+1)^8` by `H_new = 30 * 2^12 p^2 (m+1)^4 B^3` (`B = ceil(log_2(2^12 p^2 (m+1)^4)) >= 18`), proved constructively over `Nat` in Lean 4 (`k <= 2B+6` margin `91/216` vs `k >= 2B+7` via `4096 t^3 <= 7*2^t` for `t >= 23`), slashing the defect-group exponent quadratically from `O(3^m p^4 m^8)` to `O(3^m p^2 m^4 (log(pm))^3)` (`> 3.14e6x` at `p=2,m=1`, `> 1.115e13x` at `p=14401,m=1`).
  - **Exact `p >= 14401` Hethelyi-Kulshammer Threshold Certificate:** zero-axiom Lean 4 certification of all four prime-threshold inequalities in Section 4 (`j=2` exact bottleneck `14396 -> 14397`, first prime `14401`, `j=3`, `j>=4`, and `prop:bcd` `729 X > 1048576` from `X = 1439`).
