# arXiv:2612.06468 — Approaching Tsirelson's Bound on Ising Half-Chains Near Criticality

- **Author:** Itzhak Roditi
- **arXiv:** `2612.06468`
- **Contribution ID:** `2026-12-08_ising_half_chain_tsirelson_deficit`

## Formalized Results
Exact zero-float rational and quadratic-field $\mathbb Q(\sqrt 2)$ verification plus 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Rationalized Schmidt-pair CHSH deficit identity (`eq:pairdeficit`): $(p+r)\cdot 2\sqrt 2 - 2\sqrt{(p+r)^2 + 4pr} = \frac{2(p-r)^2}{\sqrt 2 (p+r) + \sqrt{(p+r)^2 + 4pr}}$ verified identically by squared cancellation $(w\cdot 2\sqrt 2)^2 - 4(w^2+4pr) = 4(p-r)^2$.
2. Exact sorted-pair upper & lower telescope (`eq:specbound`): $D(p_1, p_2) \le d_{\mathrm{sort}} \le (2\sqrt 2 - 2) p_1$ and $\sum_{i=1}^m (p_{2i-1} - p_{2i}) \le p_1$.
3. Exact Peschel half-chain Schmidt combinatorics: number of distinct-odd partitions $\gamma_m$, cumulative count $N_m = \sum_{n\le m}\gamma_n$, and parity series $\Theta(t) = \sum_{N_m\ \mathrm{odd}} t^m$ satisfying $\phi(t)\Theta(t) \equiv (1-t)^{-1} \pmod 2$ via Euler's pentagonal theorem through $m \le 40$.
4. CFT scaling exponents: central charge $\mathsf c = 1/2$ Rényi exponent $(\mathsf c/12)(n - 1/n) \to 1/24$, $M \sim (8x)^{1/16}$, and optimal comparison $(1 - 1/\sqrt 2) \le d_{\mathrm{opt}}/d_{\mathrm{sort}} \le 1$ (`eq:optcomp`, `eq:fcompare`).
