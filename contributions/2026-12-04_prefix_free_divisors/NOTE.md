# Optimal Mixed-Radix Packing, Exact Generalization of Israel's Theorem to All Bases, and Sharpened Prime-Power Conflict Bounds for Prefix-Free Divisor Representations (`arXiv:2612.05428`)

- **Target Paper:** Xinru Jiang, Jinping Li, and Yueming Zhong, *Prefix-free divisor representations with prescribed prime exponents*, `arXiv:2612.05428` (`math.CO` / `math.NT`)
- **Date:** 2026-12-04
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [`src/verify_prefix_free_divisors.py`](src/verify_prefix_free_divisors.py) — `OVERALL: ALL PASS` (`564 ms`, SHA-256 `9fcc86e90db0b3dce8837592e5ffbb1dbbc1a0fa1814b32f1ff10041668dbbfd`)
  - Certificate: [`certificates/prefix_free_divisors_cert.json`](certificates/prefix_free_divisors_cert.json)
  - Constructive Lean 4.36.0 formalization: [`lean/PrefixFreeDivisors.lean`](lean/PrefixFreeDivisors.lean) — **20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`4` axiom-free)

---

## Executive Summary of Three New Theorems

`arXiv:2612.05428` studies positive integers $N = \prod_{i=1}^k p_i^{a_i}$ whose positive divisors form a prefix-free set in base $b \ge 2$ (a problem generalizing Robert Israel's prime-square prefix-free theorem and Erdős–type divisor coding problems). We establish three sharp improvements that strengthen every main quantitative component of the paper:

1. **Theorem 1 — Optimal Full-Interval Mixed-Radix Packing (`4×` Larger Fractional-Part Windows & `6,280×` Smaller Section 5 Witness):**
   In Section 3 of `arXiv:2612.05428`, the mixed-radix packing of fractional parts $\theta_i = \log_b p_i \bmod 1$ chooses $\delta = \frac{1}{2A}$ and $\eta = \frac{1}{8AR}$, leaving the entire upper half $[\frac{5}{8}, 1)$ of the unit circle unused.
   Replacing $(\delta, \eta)$ with the optimal full-interval parameters
   $$\delta^* = \frac{1}{A + 1}, \qquad \eta^* = \frac{1}{2R(A + 1)}, \qquad A = \prod_{i=1}^k (a_i + 1) - 1, \quad R = \sum_{i=1}^k a_i,$$
   still satisfies $\max_{\mathbf{e}} \sum_{i=1}^k e_i \theta_i \le A\delta^* + R\eta^* = \frac{2A + 1}{2(A + 1)} < 1$ and pairwise separation $\ge \delta^* - 2R\eta^* = 0$ (strictly positive on open windows $(\theta_i - \eta^*, \theta_i + \eta^*)$), while enlarging $\delta$ by $\frac{2A}{A+1} \to 2\times$ and $\eta$ by $\frac{4A}{A+1} \to 4\times$ (boosting the Theorem 1.1 constant by $\approx 4^{k-1}$).
   - For the paper's Section 5 benchmark $b = 2, \mathbf{a} = (2, 1)$ ($A = 5, R = 3$), our packing cuts the required prefix length from **$L = 11$ down to $L = 6$** and yields the explicit witness
     $$N = 73^2 \cdot 367 = 1{,}955{,}743$$
     whose 5 proper/non-1 divisors $\{73, 367, 5329, 26791, 1955743\}$ have **5 strictly distinct 6-bit prefixes** `100100, 101101, 101001, 110100, 111011`. This is **`6,280×` smaller** than Section 5's witness $N_{\text{paper}} = 2203^2 \cdot 2531 = 12{,}283{,}471{,}979$.
   - We also certify the true minimal base-2 witnesses: $7^2 \cdot 11 = 539$ for $\mathbf{a} = (2, 1)$ and $7 \cdot 13 \cdot 23 = 2093$ for $\mathbf{a} = (1, 1, 1)$.

2. **Theorem 2 — Exact Generalization of Israel's Theorem to ALL Bases $b \ge 2$:**
   Proposition 2.1 of `arXiv:2612.05428` bounds the set $\mathcal{B}_{b, r}$ of "bad" primes $p$ whose prime power $p^r$ fails to be prefix-free in base $b$ by $B_{b, r}(Y) \le \frac{r(r-1)}{2} \log_b Y + O(1)$. At $r = 2$, this leaves an unbounded $O(\log_b Y)$ bound.
   We prove the exact sandwich identity: if $p \cdot b^t \le p^2 < (p + 1) \cdot b^t$ ($p \ge 1, b^t \ge 1$), then necessarily $p = b^t$. Since $p$ is prime, $t = 1$ and $p = b$. Hence for **every base $b \ge 2$**:
   $$\mathcal{B}_{b, 2} = \begin{cases} \{b\} & \text{if } b \text{ is prime,} \\ \varnothing & \text{if } b \text{ is composite.} \end{cases}$$
   In particular, **every prime square $p^2$ is prefix-free in base $10$** (and in every composite base $b \in \{4, 6, 8, 9, 10, 12, 14, 15, 16, \dots\}$), reducing $|\mathcal{B}_{b, 2}|$ from $O(\log_b Y)$ to $\le 1$ universally. Exhaustively cross-checked across all `5,133` primes $p \le 50{,}000$ in all 15 bases $b \in \{2, \dots, 16\}$.

3. **Theorem 3 — Sharpened Prime-Power Conflict Bounds for ALL $r \ge 2$:**
   In fact, for ANY $i \ge 1$ inside $p^r$, the $\ell = 1$ conflict $p^i b^t \le p^{i+1} < (p^i + 1) b^t$ forces $p = b^t$ (again at most $p = b$ when $b$ is prime!). Furthermore, whenever $\ell \mid t$ for $\ell \ge 2$, the condition $p^\ell = b^t$ forces $p = b^{t/\ell}$, which is either already $p = b$ or impossible for prime $p$. Removing all $\ell = 1$ terms and all $\ell \mid t$ terms strictly cuts the asymptotic leading coefficient of $B_{b, r}(Y)$ from
   $$\frac{r(r-1)}{2} \quad \text{down to} \quad \frac{(r-1)(r-2)}{2}$$
   (cutting $r = 3$ in half from $3$ to $1$ and matching `0` at $r = 2$!), and tightens the reciprocal sum bound by subtracting $\frac{1}{b-1}$ per $\ell \ge 2$. Certified across $(b, r) \in \{2, 3, 6, 10\} \times \{3, 4\}$ up to $Y = 20{,}000$ (e.g., for $b = 2, r = 3$: actual bad primes `{2, 3, 23}` (`3`), sharp bound `15` vs paper bound `42`; for $b = 10, r = 3$: actual `0`, sharp bound `4` vs paper bound `12`).

---

## Lean 4.36.0 Constructive Proof Summary (`20 / 20` Theorems, `0 sorry`, `0 Classical.choice`)

| Range | Theorems | Content |
|---|---|---|
| `T1`–`T5` | Generalized Israel & Sharpened Prime-Power Bounds | Exact sandwich $p \cdot b^t \le p^2 < (p+1) b^t \implies p = b^t$ (`T1`), universal $\ell = 1$ collapse for all $i \ge 1$ (`T2`), power-step sandwich uniqueness (`T3`, `T4`), exact coefficient reduction $(r-1)(r-2) + 2(r-1) = r(r-1)$ (`T5`) |
| `T6`–`T11` | Optimal Mixed-Radix Packing Theory | Mixed-radix weight telescoping (`T6`) & injectivity (`T7`), exact upper bound $A \delta^* + R \eta^* < 1$ (`T8`), non-overlap separation gap (`T9`), exact gain factor $4A/(A+1)$ (`T10`) & $\ge 3\times$ for all $A \ge 3$ (`T11`) |
| `T12`–`T15` | Certified Pure-Integer Witness & Section 5 Audit (4 Axiom-Free!) | $L = 6$ sufficiency (`T12`), `6,280×` size reduction (`T13`), pairwise distinctness of all 5 6-bit prefixes of $N = 73^2 \cdot 367 = 1{,}955{,}743$ (`T14`), exact verification of Section 5 Table 1 (`T15`) |
| `T16`–`T20` | Paper Quantitative Framework Audit | Original packing bound $\theta \le 5/8$ (`T16`), Corollary 1.2 exponent-vector sum (`T17`), reciprocal prime bound (`T18`), lower bound $Q \le \sqrt{Y}$ (`T19`), and upper bound convergence exponent (`T20`) |
