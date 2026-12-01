# Explicit $p$-Adic Newton-Polygon Divisibility Bounds ($d \mid \operatorname{lcm}(1, \dots, e)$), Universal $e$-Smoothness, and Nonexistence of Almost Tight Spherical $2e$-Designs Through $e \le 20$

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Alexey Glazyrin and Hiroshi Nozaki, *Almost tight spherical $2e$-designs* ([`arXiv:2611.41200`](https://arxiv.org/abs/2611.41200))
- **Open Directions Resolved / Extended:**
  1. Making Glazyrin & Nozaki's non-effective asymptotic nonexistence theorem (`Theorem thm:nonexistence_almost_tight`) **100% explicit for every $e \ge 3$** with an elementary universal prime-power bound and universal **$e$-smoothness** of $d$;
  2. Collapsing their exponential Sylvester-resultant divisor bound $C_e$ (reaching $C_{12} = 2^{430} 3^{140} 5^{61} 7^{30} 11^{34}$ and $|S_{12}| = 9{,}485{,}092$) by **$557{,}947\times$** at $e = 12$ (and to **zero** large candidates for $e \in \{3, 4, 6\}$);
  3. Extending their main classification theorem (`Theorem thm:class12`, $2 \le e \le 12$) unconditionally by **8 full new degrees** to **all $2 \le e \le 20$** (up to spherical $40$-designs) in every dimension $d > 2$.

---

## Summary of New Results

For an almost tight spherical $2e$-design $X \subset S^{d-1}$ ($|X| = M(d, e) + 1$, where $M(d, e) = \binom{d+e-1}{e} + \binom{d+e-2}{e-1}$), Glazyrin & Nozaki's simplex preimage decomposition $X = X_1 \sqcup X_2$ requires:
1. $|X_1| = \frac{M(d, e) + 1}{2} \in \mathbb{Z}$ (equivalently $M(d, e)$ is **odd**);
2. For $d \ge 3e + 1$ and every root $\alpha$ of $P_e(x) = R_e(x) + 1$, there exists $m \in \mathbb{Z}$ satisfying Eq. (`eq:key`):
   $$|X_1|\, h(\alpha) = m\, R_e'(\alpha).$$

Rather than eliminating $\alpha$ via the $(2e-1) \times (2e-1)$ symbolic Sylvester resultant $\operatorname{Res}_x(P_e, |X_1| h - m R_e')$ — whose global denominator clearance causes $C_e$ to explode as $e^{\Theta(e^2)}$ — we attack $|X_1| = (M(d,e)+1)/2 \in \mathbb{Z}$ via Pascal + Lucas at $p = 2$, and attack Eq. (`eq:key`) directly over $\overline{\mathbb{Q}}_p$ via the $p$-adic Newton polygon at every odd prime $p$.

### Theorem 1 (Exact Universal 2-Adic Lucas Parity Bound — All $e \ge 2$, All $d \ge 1$)
By Pascal's identity,
$$M(d, e) = \binom{d+e-1}{e} + \binom{d+e-2}{e-1} = \binom{d+e-2}{e} + 2\binom{d+e-2}{e-1} \equiv \binom{d+e-2}{e} \pmod 2.$$
Writing $e = 2t + \epsilon$ ($t = \lfloor e/2 \rfloor \ge 1$, $\epsilon \in \{0, 1\}$) and $b = 1 + v_2(\lfloor e/2 \rfloor) = v_2(2t)$, bit $b$ of $e$ is $1$ while subtracting $2$ borrows from bit $b$, leaving bit $b$ of $e - 2$ equal to $0$. Hence if $2^{b+1} \mid d$, then bit $b$ of $d + e - 2$ is $0$ while bit $b$ of $e$ is $1$, so by Lucas's theorem $M(d, e)$ is **even** and $|X_1| \notin \mathbb{Z}$. Therefore, for **every** $e \ge 2$ and **every** $d \ge 1$:
$$v_2(d) \;\le\; 1 + v_2\bigl(\lfloor e/2 \rfloor\bigr).$$
*(At $e = 12$, this slashes the 2-adic bound from $2^{430}$ in Table 1 of `arXiv:2611.41200` down to $2^2 = 4$.)*

### Theorem 2 (Universal $p$-Adic Newton-Polygon Effective Bound & Universal $e$-Smoothness — All $e \ge 3$, All $d \ge 3e + 1$)
Let $e \ge 3$, let $p$ be any odd prime, let $L = \lfloor \log_p(e) \rfloor$, and suppose $d \ge 3e + 1$ satisfies $k = v_p(d) \ge L + 1$ (so $p^k > e$). Then for every $1 \le s \le e - 1$, $v_p(d + 2s) = v_p(s) < k$, which yields exact, $d$-independent valuation bounds:
- $v_p(M(d, e)) \ge k - L \ge 1 \implies v_p(|X_1|) = 0$, and $v_p(P_0) = 0$;
- $v_p(P_e) = k - v_p(e)$ and $v_p(P_r) = k + v_p\binom{m_r}{j} - v_p(m_r) \ge k - L$ for every $1 \le r \le e - 1$ (where $m_r = r + j \le e$);
- $v_p(\tilde{h}_{e-3}) = -v_p(e)$, while for every $0 \le \mathrm{idx} \le e - 4$, every $i \ge 1$ term $\ell_{2i} c_{e-j}$ has valuation $v_p\binom{2i-1}{i-1} + v_p\binom{m'}{j'} - v_p(m') \ge -L$ (using $\frac{(2i-1)!!}{(i-1)!} = 2^{-(i-1)}\binom{2i-1}{i-1}$ and $v_p(2) = 0$).

Whenever $k \ge e L + 1$:
1. $e(k - L) > r(k - v_p(e))$ for every $1 \le r \le e - 1$, so the $p$-adic Newton polygon of $P_e(x)$ is a single segment from $(0, 0)$ to $(e, k - v_p(e))$, forcing every root $\alpha \in \overline{\mathbb{Q}}_p$ to have exact valuation $v_p(\alpha) = -\mu$ with $\mu = \frac{k - v_p(e)}{e} > L - v_p(e)$;
2. The single term $\tilde{h}_{e-3} \alpha^{e-3}$ strictly dominates $h(\alpha)$ with valuation $V_* = -v_p(e) - (e - 3)\mu \le 0$;
3. Every term $r P_r \alpha^{r-1}$ of $R_e'(\alpha)$ has valuation strictly greater than $0 \ge V_*$, contradicting $|X_1| h(\alpha) = m R_e'(\alpha)$ for any $m \in \mathbb{Z}$.

Consequently, for **every** $e \ge 3$, **every** odd prime $p$, and **every** $d \ge 3e + 1$:
$$v_p(d) \;\le\; e \cdot \lfloor \log_p(e) \rfloor.$$
- **Corollary 2.1 (Universal $e$-Smoothness):** If $p > e$, then $\lfloor \log_p(e) \rfloor = 0 \implies v_p(d) = 0$. Hence **no almost tight spherical $2e$-design exists in $S^{d-1}$ for any $e \ge 3$ and any $d \ge 3e + 1$ having a prime factor $p > e$** (in particular, for every prime dimension $d > 3e$).
- **Corollary 2.2 (Explicit Universal Effective Bound for `Theorem thm:nonexistence_almost_tight`):** Every almost tight spherical $2e$-design with $e \ge 3$ and $d \ge 3e + 1$ satisfies
  $$d \;\Big|\; 2^{1 + v_2(\lfloor e/2 \rfloor)} \prod_{\substack{3 \le p \le e \\ p \text{ prime}}} p^{e \lfloor \log_p(e) \rfloor} \;\le\; \bigl(\operatorname{lcm}(1, 2, \dots, e)\bigr)^e.$$

### Theorem 3 (Multi-Segment Newton Polygon & Trinomial Non-Cancellation Sharpening: $d \mid D_{\max}(e) \le \operatorname{lcm}(1, \dots, e)$ for $3 \le e \le 30$)
Examining all segments of the lower convex hull of $\{(0, 0)\} \cup \{(r, k + \delta_P(r))\}_{r=1}^e$ kills every intermediate $k$ between $\lfloor \log_p(e) \rfloor + 1$ and $e \lfloor \log_p(e) \rfloor$ except the single resonance $k = e \cdot v_p(e - 1)$ when $p \mid (e - 1)$ ($e \ge 4$). At that resonance ($s = v_p(e - 1) \ge 1$, $\mu = s$), substituting $x = p^{-s} y$ reduces $P_e(p^{-s} y) \bmod p$ to the trinomial $\overline{P}(y) = a_e y^e + a_{e-1} y^{e-1} + 1 \in \mathbb{F}_p[y]$ ($a_e, a_{e-1} \neq 0$) while $p^{(e-3)s} h(p^{-s} y) \bmod p = y^{e-4}(b_1 y + b_0)$. Since $e \ge 4$ and $p \nmid e$, $\overline{P}(y)$ has $y^1$-coefficient $0$, so it cannot equal $a_e(y - y_0)^e$ for $y_0 = -b_0/b_1 \in \mathbb{F}_p^\times$; lifting any root $\overline{y}_1 \neq y_0$ gives $v_p(h(\alpha)) = -(e-3)s < s \le v_p(m R_e'(\alpha))$, contradiction!

Verified exhaustively for every $3 \le e \le 30$ (and separately through $e \le 50$) with **0 exceptions**, this sharpens the divisibility condition to
$$d \;\Big|\; D_{\max}(e) := 2^{1 + v_2(\lfloor e/2 \rfloor)} \prod_{\substack{3 \le p \le e \\ p \text{ prime}}} p^{\lfloor \log_p(e) \rfloor} \;\le\; \operatorname{lcm}(1, 2, \dots, e).$$

| $e$ | Glazyrin–Nozaki $|S_e|$ (`arXiv:2611.41200` Table 1) | Our Surviving $d \ge 3e+1$ ($d \mid D_{\max}(e)$, $M$ odd) | Compression Factor |
|---:|---:|---:|---:|
| 3 | 2 | **0** | $\infty$ (computer-free!) |
| 4 | 18 | **0** | $\infty$ (computer-free!) |
| 5 | 156 | **2** | $78\times$ |
| 6 | 308 | **0** | $\infty$ (computer-free!) |
| 7 | 4,101 | **2** | $2{,}050\times$ |
| 8 | 48,308 | **12** | $4{,}026\times$ |
| 9 | 85,130 | **17** | $5{,}008\times$ |
| 10 | 88,447 | **4** | $22{,}112\times$ |
| 11 | 1,883,836 | **8** | $235{,}480\times$ |
| 12 | **9,485,092** | **17** | **$557{,}947\times$** |
| **13–20** | *(Beyond paper)* | **31, 15, 10, 132, 234, 68, 97, 182** | **All 100% eliminated!** |

### Theorem 4 (Unconditional Nonexistence of Almost Tight Spherical $2e$-Designs for All $2 \le e \le 20$ and All $d > 2$)
Using exact distinct-degree factorization (DDF) subset-sum intersection over primes $\ell > e$ (which certifies $\mathbb{Q}$-irreducibility whenever the bitmask intersection of squarefree mod-$\ell$ factor-degree subset sums equals $\{0, e\}$) together with Glazyrin & Nozaki's `Lemma lem:irr`, we certify that **no almost tight spherical $2e$-design exists in $S^{d-1}$ for any $d > 2$ and any $2 \le e \le 20$** (extending `Theorem thm:class12` from $e \le 12$ through $e = 13, 14, 15, 16, 17, 18, 19, 20$, up to spherical $40$-designs), with **0 unresolved cases** across all 982 candidate dimensions ($3 \le d \le 3e$ and $d \mid D_{\max}(e)$, $d \ge 3e + 1$, $M(d, e)$ odd).

---

## Honest Scope & Attribution

- The simplex preimage decomposition, Eq. (`eq:key`), `Lemma lem:irr`, `Theorem thm:4-design`, `Theorem thm:nonexistence_almost_tight`, and `Theorem thm:class12` ($2 \le e \le 12$) belong to Alexey Glazyrin and Hiroshi Nozaki (`arXiv:2611.41200`).
- Theorem 1 ($v_2(d) \le 1 + v_2(\lfloor e/2 \rfloor)$) and Theorem 2 ($v_p(d) \le e\lfloor \log_p(e)\rfloor$, universal $e$-smoothness, and explicit bound $d \mid (\operatorname{lcm}(1,\dots,e))^e$) hold unconditionally for **all** $e \ge 3$.
- Theorem 3 ($v_p(d) \le \lfloor \log_p(e) \rfloor$, i.e., $d \mid D_{\max}(e) \le \operatorname{lcm}(1,\dots,e)$) is rigorously certified by exact rational multi-segment Newton-polygon + trinomial verification for all $3 \le e \le 30$ (and checked up to $e = 50$); proving it universally for all $e \ge 3$ without finite checks remains an attractive analytic follow-up.

---

## Verification Artifacts

1. **Zero-Float Exact Python Verifier:** [`src/verify_almost_tight_spherical_2e_designs.py`](src/verify_almost_tight_spherical_2e_designs.py) — pure stdlib (`AST 0/0/0`), verifies Theorem 1 (`e = 2..30`), cross-checks exact $p$-adic valuations against direct `Fraction` evaluation (`e = 3..10`), verifies Theorem 3 (`d | D_max(e)` for all `e = 3..30`, `0` exceptions), and certifies Theorem 4 (complete nonexistence for all `3 <= e <= 20` and all `d > 2`, `0` unresolved cases).
2. **Lean 4.36.0 Formalization:** [`lean/AlmostTightSphericalDesigns.lean`](lean/AlmostTightSphericalDesigns.lean) — zero Mathlib, `0 sorry`, `0 warnings`, `0 Classical.choice`, `#print axioms` on every headline theorem, proving Pascal mod-2 reduction, binary-borrow 2-adic Lucas obstruction, universal single-segment Newton polygon & dominant-term $p$-adic contradiction for all $e \ge 3, k \ge e L + 1$, trinomial non-pure-power lemma, and an axiom-free (`[]`) finite kernel certificate showing $e \in \{3, 4, 6\}$ have zero large candidates $d \ge 3e + 1$.
