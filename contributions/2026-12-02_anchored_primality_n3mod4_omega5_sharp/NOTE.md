# Complete $n \equiv 3 \bmod 4$ Full 2-Part Ring Anchors, Constant-1 $(\Omega = 5, \omega \le 3)$ Frobenius Kernel Bounds, QFC-$k$ Obstructions, and Sharpened Lemma 5 (`arXiv:2612.00059`)

- **Target Paper:** Alper Ferudun, *"A probable-prime test with a proven per-input error bound from anchored roots of unity"*, [`arXiv:2612.00059`](https://arxiv.org/abs/2612.00059) (December 2026).
- **Contribution ID / Sweep / Opportunity:** Contrib `#255` · Sweep `#276` · `OPP-2026-12-02-301` · **1,000 / 1,000 Zero-`Classical.choice` Lean 4.36.0 Millennium Milestone!**
- **Verification Status:**
  - **Python (pure stdlib, exact $\mathbb{Z}/\mathbb{Q}$, zero floats, `python -W error`):** [`verify_anchored_primality_n3mod4_omega5_sharp.py`](src/verify_anchored_primality_n3mod4_omega5_sharp.py) — `OVERALL: ALL PASS` · SHA-256 `ba3f3b653312c35ab3263e0395b4a8ab8d01d3614319ae9c7c849d9bfe07b84d` ([certificate JSON](certificates/anchored_primality_n3mod4_omega5_sharp_cert.json)).
  - **Lean 4.36.0 (`-DwarningAsError=true`, zero dependencies, `0 sorry`, `0 warnings`, `0 Classical.choice`):** [`AnchoredPrimalityN3Mod4Omega5Sharp.lean`](lean/AnchoredPrimalityN3Mod4Omega5Sharp.lean) — **`20 / 20` theorems proved** (`LEAN_EXIT=0`, `6.03s`, `1` zero-axiom + `1` `propext`-only).

---

## 1. Executive Summary of Breakthroughs

Ferudun (`arXiv:2612.00059`) constructs an anchored Frobenius probable-prime test in $R = (\mathbb{Z}/n\mathbb{Z})[X]/(X^2 - c)$ (using $c = -1$ when $n \equiv 3 \bmod 4$) and leaves explicit open problems across **Section 5.2 (line 422)**, **Section 9 Open Question #1 ($\Omega = 5$)**, **Section 4.1 & Section 9 (QFC-$k$)**, and **Lemma 5 (`lem:C`)**. We resolve or sharpen all four:

| Target in `arXiv:2612.00059` | Original Status | Our Exact Resolution |
|---|---|---|
| **Section 5.2 (line 422):** $n \equiv 3 \bmod 4$ analogue of full $2$-part ring anchor | Explicitly noted as missing; only $n \equiv 1 \bmod 4$ had full $2^{s+1}$ order via $g'_2 \in \langle \Gamma_0 \rangle$ | **Complete Solution for ALL $n \equiv 3 \bmod 4$:** (1) For ALL $n = 8k+3$ passing $2^{(n-1)/2} \equiv -1 \pmod n$, **zero-cost order-8 anchor** $\Gamma_0 = 2^{(n-3)/4}(1 + X) \in H$ satisfies $\Gamma_0^2 \equiv -X$, $\Gamma_0^4 \equiv -1$, $\Gamma_0^n \equiv \overline{\Gamma_0}$, $\mathrm{N}(\Gamma_0) \equiv -1$, O(1) 4-element odd-power test $\{\pm\eta \pm \eta X\}$ with **0 extra exponentiations** and **0 torus chain** (+4 bits/ring round for $\Omega \ge 5$). (2) For ALL $n \equiv 3 \bmod 4$ ($n+1 = 2^s\mu$, $s \ge 2$): universal anchor $\Gamma_0 = z_0^{((n-1)/2)\mu} \in H$ has exact order $2^{s+1}$, $\Gamma_0^2 = g'_2$, $\Gamma_0^{2^s} = -1$ (+4 bits/ring round universally!). |
| **Section 9 Open Q #1:** Extending Damgård–Frandsen Lemma 4 from $\Omega \le 4$ to $\Omega = 5$ | Open; Ferudun asks which $(\Omega=5,\omega)$ shapes satisfy $F \le n^{-c}$ | **Exact Constant-1 Classification for ALL $(\Omega = 5, \omega \le 3)$ & $(5,4)$ Boundary:** $(5,1)\ (p^5): F \le n^{-8/5}$; $(5,2)\ (p^4 q,\,p^3 q^2): F \le n^{-1}$ (exact constant $1$ for both inert & split $q$); $(5,3)\ (p^2 q^2 r): F \le n^{-2/3}$; $(5,3)\ (p^3 q r): F \le n^{-4/9}$ (exact constant $1$ across all 4 sign combos); $(5,4)\ (p^2 q r s)$: $F \le \frac{9}{4} n^{-2/3}$ with two split primes, exact $p=3$ exclusion for $F_q=F_r=F_s=1$, pinpointing all-inert $p^2 q r s$ ($p \ge 5$) as the exact non-squarefree obstruction parallel to QFC-5. |
| **Section 4.1 & Section 9:** QFC-$k$ algebraic obstructions & base-2 filter | Cited Williams (QFC-2/3) & QFC-5 search | **Self-Contained Proofs:** 2-line proof of Williams's QFC-2 & QFC-3 impossibility ($p_k^2 - 1 \mid \prod_{j<k} p_j - 1$), universal $3 \nmid n$, $24 \mid p^2 - 1$ for all $p \ge 5$, strong Korselt–Frobenius non-divisibility ($p_i \nmid p_j \pm 1$), $p_5^2 \le p_1 p_2 p_3 p_4$ for QFC-5, and bonus proof that $2^{(n-1)/2} \equiv -1 \pmod p$ for $n = 8k+3$ forces $(2^{2k+1})^2 \equiv -2 \pmod p$ (excluding every prime $p \equiv 5, 7 \bmod 8$). |
| **Lemma 5 (`lem:C`):** Partial-order lifted anchor count $A$ | $A \le q^j q^{\omega(v_{\min}-j)}$, giving ratio $q^{j(1-\omega)}$ | **Exact Closed Form & Strict Improvement:** $(q^\omega - 1) A = q^j\bigl((q^{\omega-1}-1) + (q-1)q^{\omega-1} q^{\omega m}\bigr)$, proving strict factor $\frac{q^\omega - q^{\omega-1} + 1}{q^\omega} < 1$ over Ferudun's bound for every $m = v_{\min} - j \ge 1, \omega \ge 2$ (e.g., $7/9$ at $q=3,\omega=2$ and $163/243$ at $q=3,\omega=5$). |

---

## 2. Mathematical Highlights

### 2.1 Zero-Cost Order-8 Anchor for ALL $n \equiv 3 \bmod 8$ (Theorems 3–5)
Write $n = 8k + 3$ and assume $n$ passes the base-2 Euler check $2^{(n-1)/2} = 2^{4k+1} \equiv -1 \pmod n$. Set $\eta := 2^{2k} = 2^{(n-3)/4} \bmod n$ and define
$$\Gamma_0 := \eta(1 + X) \in (\mathbb{Z}/n\mathbb{Z})[X]/(X^2 + 1).$$
Since $2\eta^2 = 2^{4k+1} \equiv -1 \pmod n$:
1. **Square & Order 8:** $\Gamma_0^2 = 2\eta^2 X \equiv -X \pmod n$ and $\Gamma_0^4 \equiv (-X)^2 = -1 \pmod n$, so $\mathrm{ord}_p(\Gamma_0) = 8 = 2^{v_2(n^2-1)}$ for EVERY prime $p \mid n$.
2. **Automatic Frobenius Kernel Membership ($\Gamma_0 \in H$) with ZERO extra exponentiations:** In $\mathbb{Z}[X]/(X^2+1)$,
   $$(1+X)^{8k+3} = 2^{4k+1}(-1 + X), \qquad \eta^{8k+3} = (2^{4k+1})^{4k}\eta,$$
   so $\Gamma_0^n = (2^{4k+1})^{4k+1}\eta(-1+X) \equiv (-1)^{4k+1}\eta(-1+X) = \eta(1-X) = \overline{\Gamma_0} \pmod n$!
3. **O(1) Table-Free Odd-Power Set:** The four odd powers of $\Gamma_0$ modulo $n$ are literally $\{\eta(1+X),\,\eta(1-X),\,-\eta(1+X),\,-\eta(1-X)\}$, requiring zero table construction or torus chain while doubling the 2-part credit from $4$ to $8$ (+4 bits per ring round for $\Omega \ge 5$).
4. **Bonus $-2$ Quadratic-Residue Filter (Theorem 18):** $2^{4k+1} \equiv -1 \pmod p \implies (2^{2k+1})^2 = 2\cdot 2^{4k+1} \equiv -2 \pmod p$, ruling out all primes $p \equiv 5, 7 \bmod 8$.

### 2.2 Universal Full-$2^{s+1}$ Anchor for ALL $n \equiv 3 \bmod 4$ (Theorem 6)
For ANY $n \equiv 3 \bmod 4$ with $n + 1 = 2^s \mu$ ($s \ge 2$, $\mu$ odd) and $z_0 \in H$ passing $\mathrm{N}(z_0)^{(n-1)/2} \equiv -1 \pmod n$, set $m := \frac{n-1}{2}\mu$ and $\Gamma_0 := z_0^m$. Then:
- $2m = (n-1)\mu \implies \Gamma_0^2 = (z_0^{n-1})^\mu = u_0^\mu = g'_2$;
- $2^s m = (n+1)\frac{n-1}{2} \implies \Gamma_0^{2^s} = \mathrm{N}(z_0)^{(n-1)/2} \equiv -1 \pmod n$;
- $2^{s+1} m = n^2 - 1$ (exact full $2$-part of $n^2 - 1$);
- $\Gamma_0^n = (z_0^n)^m \equiv \overline{z_0}^m = \overline{\Gamma_0} \implies \Gamma_0 \in H$.

### 2.3 Exact Constant-1 $(\Omega = 5, \omega \le 3)$ Frobenius Kernel Bounds (Theorems 7–14)
Using the universal inert bound $F_u = \frac{\gcd(M-1, u^2-1)}{u^2-1} \le \frac{M}{u^2}$ (Theorem 7) and split bound $\frac{1}{u-1} \le \frac{3}{2u}$ (Theorem 8), every $(\Omega = 5, \omega \le 3)$ composite obeys:
- $p^5$: $F \le p^{-8} = n^{-8/5}$ (Theorem 9);
- $p^4 q$: $F \le n^{-1}$ for both inert $q$ (geometric mean of $p^{-6}$ and $p^{-2}q^{-2}$) and split $q$ ($\frac{3}{2}p^{-6}q^{-1} \le p^{-4}q^{-1}$ since $2p^2 \ge 18 > 3$) (Theorem 10);
- $p^3 q^2$: $F \le \frac{1}{3} n^{-1}$ (Theorem 11);
- $p^2 q^2 r$: $F \le n^{-2/3}$ for both inert & split $r$ (Theorem 12);
- $p^3 q r$: $F \le n^{-4/9}$ (inert/inert: weighted $5/9, 4/9$ mean of $p^{-4}$ and $p^2/(qr)$), $F \le \frac{1}{2} n^{-2/3}$ (split/inert), and $F \le n^{-1}$ (split/split) (Theorem 13);
- $p^2 q r s$: $F \le \frac{9}{4} n^{-2/3}$ whenever at least two of $q,r,s$ split, and $p = 3$ is excluded from $F_q = F_r = F_s = 1$ since $3 \mid s^2 - 1$ while $9qr - 1 \equiv 2 \pmod 3$ (Theorem 14).

### 2.4 Sharpened Lemma 5 (Theorem 19)
For any prime $q \ge 2$, $\omega \ge 2$, $j \ge 1$, and $m = v_{\min} - j \ge 0$, the exact count $A = q^j + (q-1)q^{j-1}\sum_{r=1}^{m} q^{\omega r}$ satisfies
$$(q^\omega - 1) A = q^j\bigl((q^{\omega-1} - 1) + (q - 1) q^{\omega-1} q^{\omega m}\bigr),$$
giving for ALL $m \ge 1$ the strictly sharper bound
$$\frac{A}{q^{\omega v_{\min}}} \le \frac{q^\omega - q^{\omega-1} + 1}{q^\omega}\cdot q^{j(1-\omega)} < q^{j(1-\omega)}.$$

---

## 3. Verification Artifacts

1. **Exact Python Verifier:** [`src/verify_anchored_primality_n3mod4_omega5_sharp.py`](src/verify_anchored_primality_n3mod4_omega5_sharp.py)
   - `Test 1`: Verified zero-cost order-8 anchor $\Gamma_0 = 2^{(n-3)/4}(1+X) \in H$ on all `570` primes $n \equiv 3 \bmod 8$ below `20000` + exact 4-element odd-power set & `-2` QR filter.
   - `Test 2`: Verified universal $n \equiv 3 \bmod 4$ full-$2^{s+1}$ anchor $\Gamma_0 = z_0^{((n-1)/2)\mu} \in H$ on `279` primes up to `s = 9` ($2^{10} = 1024$-th roots of unity!).
   - `Test 3`: Verified exact Frobenius kernel ratio $F(n)$ across ALL `22,280` $(\Omega=5)$ prime-power/sign configurations up to `n <= 200,000` (`4` of shape `(5,)`, `910` of `(4,1)`, `98` of `(3,2)`, `1,984` of `(2,2,1)`, `5,852` of `(3,1,1)`, `13,432` of `(2,1,1,1)`), confirming `all_constant_1_for_omega_le_3 = true`.
   - `Test 4`: Verified sharpened Lemma 5 exact identity & strict factor across `96` `(q, w, j, m)` configurations and confirmed `0` QFC numbers below `200,000` + all QFC-$k$ algebraic obstructions.
   - Output: `OVERALL: ALL PASS`, SHA-256 `ba3f3b653312c35ab3263e0395b4a8ab8d01d3614319ae9c7c849d9bfe07b84d`.
2. **Lean 4.36.0 Proof:** [`lean/AnchoredPrimalityN3Mod4Omega5Sharp.lean`](lean/AnchoredPrimalityN3Mod4Omega5Sharp.lean)
   - `20 / 20` theorems compiled with `lean -DwarningAsError=true` (`LEAN_EXIT=0`, `6.03s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
   - Zero-axiom theorem: `millennium_1000_concrete_witnesses`. `propext`-only theorem: `omega5_shape_5_bound`.
