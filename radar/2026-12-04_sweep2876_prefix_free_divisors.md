# Sweep #2876 — Optimal Mixed-Radix Packing (`6,280x` Smaller Witness), Exact All-Base Israel Theorem & Sharpened Prime-Power Bounds for Prefix-Free Divisors (`arXiv:2612.05428`)

- **Date:** 2026-12-04
- **Paper:** Xinru Jiang, Jinping Li, and Yueming Zhong, *Prefix-free divisor representations with prescribed prime exponents*, `arXiv:2612.05428` (`math.CO` / `math.NT`)
- **Contribution:** [#2801 — `contributions/2026-12-04_prefix_free_divisors/NOTE.md`](../contributions/2026-12-04_prefix_free_divisors/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2899` | **Lemma ID:** `LEM-2026-12-04-333315632`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`564 ms`, SHA-256 `9fcc86e90db0b3dce8837592e5ffbb1dbbc1a0fa1814b32f1ff10041668dbbfd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` axiom-free).

## Key Advances
1. **Optimal Full-Interval Mixed-Radix Packing (`4x` Window Gain & `6,280x` Smaller Witness):** Replacing $(\delta, \eta) = (\frac{1}{2A}, \frac{1}{8AR})$ with $\delta^* = \frac{1}{A+1}, \eta^* = \frac{1}{2R(A+1)}$ widens windows by $\frac{4A}{A+1} \to 4\times$ (boosting Theorem 1.1's constant by $\approx 4^{k-1}$), shrinks Section 5's prefix length for $b=2, \mathbf{a}=(2,1)$ from $L=11$ to **$L=6$**, and produces the explicit witness $N = 73^2 \cdot 367 = 1{,}955{,}743$ (**`6,280x` smaller** than $2203^2 \cdot 2531 = 12{,}283{,}471{,}979$).
2. **Exact Generalization of Israel's Theorem to ALL Bases $b \ge 2$:** Proves $\mathcal{B}_{b,2} = \{b\}$ for prime $b$ and $\varnothing$ for composite $b$ (so every prime square is prefix-free in base 10), replacing Proposition 2.1's unbounded $O(\log_b Y)$ bound at $r=2$ with exact count $\le 1$.
3. **Sharpened Prime-Power Conflict Bounds for ALL $r \ge 2$:** Eliminating all $\ell=1$ and $\ell \mid t$ conflicts cuts the asymptotic leading coefficient of $B_{b,r}(Y)$ from $\frac{r(r-1)}{2}$ down to $\frac{(r-1)(r-2)}{2}$ (cutting $r=3$ in half).
