# Radar Sweep #22 — Derandomized Sunflower Method-of-Moments Barrier, Stirling-Drop Repair, and Dual-BCH/Golay Bounds (`arXiv:2611.23109v1`, Q1)

- **Date:** 2026-11-30
- **Source:** Cavalar–Fabris–Mukhopadhyay–Srinivasan–Yehudayoff, *Derandomized Sunflowers and Radical Lower Bounds* (`arXiv:2611.23109v1`), Open Question 1 (`kolinhuang0427/open-math-results/targets/cavalar-2611.23109-derand-sunflowers`, advancing `OPP-2026-11-29-07`).
- **Contribution Built:** Contribution #28 (`contributions/2026-11-30_derand-sunflower-moments-barrier-and-bch/`), `OPP-2026-11-30-36`.
- **Compound Link:** Bridges to `lluiseriksson/sunflower-base-certificates`.

## Key Findings
1. **Method-of-Moments Impossibility Barrier (even at $t = \infty$):** On $K_{r,\dots,r}^{(w)}$, $\operatorname{Var}(Y)/\mu^2 = (1 + \frac{1-q}{qr})^w - 1$ exactly, so every even-moment Markov bound on $Y$ is $\ge 1$ whenever $r \le \frac{1-q}{q(2^{1/w}-1)} \sim \frac{1-q}{\ln 2}\frac{w}{q}$. Reaching Q1's $r = O(\frac{1}{q}\log(w/\delta))$ requires abandoning moment bounds on $Y$.
2. **Forensic Stirling-Drop Repair (`writeup.tex` L1090 & L1128):** Identified Cavalar et al.'s silent omission of the set-partition count $S_{c_1}(p, m)$ (missing $(p-1)!! = 105$ at $p=8, m=4, c_1=0$) after prematurely bounding $a_j \le p$ in L1090, plus their factor-of-2 loose singleton floor $c_1 \ge m - p/2$. Repaired cleanly via Multinomial–Cayley cancellation ($a^a \le 4^a a!$, $p! \le m!\,p^{p-m}$, sharp $c_1 \ge 2m - p$).
3. **Explicit $t$-Wise Lower Bounds + Pure-$\mathbb{Q}$ Krawtchouk Dual-LP:** Dual-BCH codes on $K_{r,\dots,r}^{(w)}$ force $r \ge (w/\delta)^{1/\lfloor t/2 \rfloor} - 1$ and $t = \Omega(\frac{\log(w/\delta)}{\log\log(w/\delta)})$ for ALWZ spreadness; pure-$\mathbb{Q}$ Krawtchouk upper bound $(\sum_{j=0}^k \binom{r}{j}(\frac{q}{1-q})^j)^{-1}$ is exact on Hadamard ($t=2$, all $m$) and Dual Perfect Binary Golay $[23, 11, 8]$ ($t=6$, $\Pr[0^{23}] = 1/2048$).

## Verification Status
- **Lean 4.36.0 (`DerandSunflowerBarriers.lean`):** `EXIT 0`, `-DwarningAsError=true`, 8/8 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`.
- **Python (`verify_derand_sunflower_barriers.py`):** `python -W error`, AST-audited `0` floats/`0` `ast.Div`, `OVERALL: ALL PASS` (`SHA256-16: d7bdf21a3feeb516`).

## Next Frontier Direction for Q1
To positively resolve Question 1 (closing the gap between $t = \Omega(\frac{\log(w/\delta)}{\log\log(w/\delta)})$ and $t = O(w\log(1/\delta))$), one must replace global moment bounds on $Y$ with a **derandomized encoding/potential argument** (à la Rao / BCW / ALWZ iterative base-certificate peelings, linking directly to `lluiseriksson/sunflower-base-certificates`) that only tests $O(\log(w/\delta))$-sized variable neighborhoods per peeling round.
