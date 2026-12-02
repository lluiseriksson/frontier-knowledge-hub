# Brauer's Problem 21 & the Héthelyi–Külshammer Conjecture (`arXiv:2612.02126`): OUR Unconditional Quadratic Exponent Reduction (`O(3^m p^4 m^8) → O(3^m p^2 m^4 (log(pm))^3)`) & Exact `p ≥ 14401` Threshold Certification in Lean 4

**Original Paper & Attribution:** Xiang Fan, *"Brauer's problem 21"*, `arXiv:2612.02126` (2026). All original group- and block-theoretic reductions, Proposition `prop:fixed-prime` (`H_Fan = 2^{45} p^4 (m+1)^8`), Theorem `thm:prime-bound` (the Héthelyi–Külshammer conjecture for `p ≥ 14401`), and Theorem `thm:p21` belong to Xiang Fan.

**What Is New (Our Verified Unconditional Sharpening & Threshold Audit):**
1. **OUR Quadratic Exponent Reduction for `prop:fixed-prime` & `thm:p21`:**
   - On line 195 of `BrauerP21_arXiv1.tex`, Xiang Fan replaces `C (log₂(2h))³` (`C = 2^{12} p² (m+1)⁴`) by `2⁷ C √h` and applies AM-GM, squaring `C` into `H_Fan(p, m) = 2^{45} p⁴ (m+1)⁸`.
   - We replace `H_Fan` by **`H_new(p, m) = 30 · 2^{12} p² (m+1)⁴ B³`** (`B = ⌈log₂(2^{12} p² (m+1)⁴)⌉ ≥ 18`), proving constructively over `Nat` in Lean 4 (`0 Classical.choice`, zero calculus!) via the exact split `k ≤ 2B + 6` (case-1 margin `91/216 > 0`) vs `k ≥ 2B + 7` (`4096 t³ ≤ 7 · 2^t` for all `t ≥ 23`) that `128(C k³ + m + 7) ≤ 7h + 56 H_new`, giving `h ≤ 8e + H_new` while preserving every remaining step (`O_p(G)=1`, `a ≥ 2, t = r`, `a = 1`, and the `3^r` induction).
   - **Impact:** Slashes the defect-group exponent quadratically in BOTH `p` and `m` from `O(3^m p⁴ m⁸)` to **`O(3^m p² m⁴ (log(pm))³)`** — a **`> 3.14 × 10⁶×`** reduction at `(p=2, m=1)` and **`> 1.115 × 10¹³×`** reduction at `(p=14401, m=1)`!
2. **Exact Héthelyi–Külshammer `p ≥ 14401` Bottleneck Certificate:**
   - Certifies with zero axioms in Lean 4 all four prime-threshold inequalities in Section 4 (`j = 2` bottleneck `(p+1)² > 14400(p-1)` failing at `14396` and holding for all `p ≥ 14397`, first prime `14401`; `j = 3`; `j ≥ 4`; and `prop:bcd` AM-GM `729 X > 1048576` from `X = 1439`).

## Machine Verification
- **Zero-Float Python Verifier (`verify_brauer_p21_sharpening.py`):** `AST_AUDIT: 0/0/0`, `SHA256-16: 95e86df4a2cd60ae`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`BrauerP21Sharpening.lean`):** `lean -DwarningAsError=true` — `6/6` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).
