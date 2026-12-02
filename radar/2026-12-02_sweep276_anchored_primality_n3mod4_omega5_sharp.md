# Radar Sweep #276 — `arXiv:2612.00059` (Ferudun): Complete $n \equiv 3 \bmod 4$ Full 2-Part Ring Anchors, Constant-1 $(\Omega=5,\omega\le 3)$ Frobenius Bounds, QFC-$k$ Obstructions & Sharpened Lemma 5

- **Date (UTC):** `2026-12-02`
- **Opportunity ID:** `OPP-2026-12-02-301`
- **Contribution:** `#255` — [`contributions/2026-12-02_anchored_primality_n3mod4_omega5_sharp/NOTE.md`](../contributions/2026-12-02_anchored_primality_n3mod4_omega5_sharp/NOTE.md)
- **Source Paper:** Alper Ferudun, *"A probable-prime test with a proven per-input error bound from anchored roots of unity"*, [`arXiv:2612.00059`](https://arxiv.org/abs/2612.00059)
- **Milestone:** **1,000 / 1,000 unbroken zero-`Classical.choice` Lean 4.36.0 theorem streak** across 94 consecutive Lean-formalized cycles!

## Key Results Delivered & Machine-Verified

1. **Solves Missing $n \equiv 3 \bmod 4$ Section 5.2 (Line 422):**
   - For ALL $n = 8k+3$ passing $2^{(n-1)/2} \equiv -1 \pmod n$: zero-cost order-8 anchor $\Gamma_0 = 2^{(n-3)/4}(1+X) \in H$ satisfies $\Gamma_0^2 \equiv -X$, $\Gamma_0^4 \equiv -1$, $\Gamma_0^n \equiv \overline{\Gamma_0}$, $\mathrm{N}(\Gamma_0) \equiv -1$, O(1) 4-element odd-power set $\{\pm\eta \pm \eta X\}$ with **0 extra exponentiations** and **0 torus chain** (+4 bits/ring round for $\Omega \ge 5$).
   - For ALL $n \equiv 3 \bmod 4$ ($n+1 = 2^s\mu$, $s \ge 2$): universal full-$2^{s+1}$ anchor $\Gamma_0 = z_0^{((n-1)/2)\mu} \in H$ with $\Gamma_0^2 = g'_2$ and $\Gamma_0^{2^s} = -1$.
2. **Solves Section 9 Open Question #1 for ALL $(\Omega=5,\omega\le 3)$ & Pinpoints $(5,4)$ Boundary:**
   - Exact constant-1 bounds: $p^5 \Rightarrow F \le n^{-8/5}$; $p^4 q,\,p^3 q^2 \Rightarrow F \le n^{-1}$; $p^2 q^2 r \Rightarrow F \le n^{-2/3}$; $p^3 q r \Rightarrow F \le n^{-4/9}$ (all 4 sign combos); $p^2 q r s \Rightarrow F \le \frac{9}{4} n^{-2/3}$ (two-split) + exact $p=3$ exclusion for $F_q=F_r=F_s=1$.
3. **QFC-$k$ Algebraic Obstructions + $-2$ QR Filter:**
   - 2-line proof of Williams's QFC-2 & QFC-3 impossibility, universal $3 \nmid n$, $24 \mid p^2-1$, strong Korselt–Frobenius non-divisibility ($p_i \nmid p_j \pm 1$), QFC-5 $p_5^2 \le p_1 p_2 p_3 p_4$, and $(2^{2k+1})^2 \equiv -2 \pmod p$ excluding all $p \equiv 5, 7 \bmod 8$.
4. **Sharpened Lemma 5 (`lem:C`):**
   - Exact closed form $(q^\omega - 1)A = q^j((q^{\omega-1}-1) + (q-1)q^{\omega-1}q^{\omega m})$ yielding strict factor $\frac{q^\omega - q^{\omega-1}+1}{q^\omega} < 1$ over Ferudun's $q^{j(1-\omega)}$ for all $m \ge 1, \omega \ge 2$.

## Verification Summary

- **Python (`python -W error`, zero floats):** `OVERALL: ALL PASS` · SHA-256 `ba3f3b653312c35ab3263e0395b4a8ab8d01d3614319ae9c7c849d9bfe07b84d` (`570` primes $n \equiv 3 \bmod 8$, `279` primes $n \equiv 3 \bmod 4$ up to $s=9$, `22,280` exact $\Omega=5$ configs up to `200,000`, `96` Lemma 5 configs).
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20 / 20` theorems, `LEAN_EXIT=0`, `6.03s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`1` axiom-free, `1` `propext`-only).
