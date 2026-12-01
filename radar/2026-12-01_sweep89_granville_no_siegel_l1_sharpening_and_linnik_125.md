# Frontier Radar — Consequences of "No Siegel Zeros" (`arXiv:2611.40179v3`): +71.57% $L(1,\chi)$ Sharpening & Elementary Linnik $Q^{138} \to Q^{125}$

- **Paper:** Andrew Granville, *Consequences of "No Siegel zeros"*, [`arXiv:2611.40179v3`](https://arxiv.org/abs/2611.40179) (2026).
- **Contribution Package:** `contributions/2026-12-01_granville-no-siegel-l1-sharpening-and-linnik-125/`

## Key Discoveries & Machine-Verified Artifacts

1. **+71.57% Elementary Sharpening of `Corollary 3` (`cor:L1`):** Balancing the Dirichlet hyperbola at $U = 2\sqrt{t}|d|^{1/4}\sqrt{\log|d|}$ (dropping $y$ from $|d|(\log|d|)^5$ to $|d|^{1/2}(\log|d|)^4$) and retaining $-\log^2 y$ boosts Granville's elementary lower bound from $L(1,(d/\cdot)) \ge \frac{1}{5\log|d|}$ (`0.2000`) to **$\frac{6 - 4\sqrt{2}}{\log|d|}$ (`0.343146`, $+71.57\%$; pure-integer witness $B = 3 \implies \frac{12}{35} > \frac{1}{3}$!)**, with exact $\mathbb{Z}[\sqrt{2}]$ optimality proved in Lean 4.
2. **Elementary Linnik Exponent $Q^{138} \to Q^{125}$ ($-13$ Full Powers of $Q$):** Observing that `Lemma 11` never uses primes above $x^{\rho_2} = Q^{\rho_2 B}$ (giving $Q^{130.64} < Q^{131}$ on Granville's unedited parameters), adding 1-line $\nu = 1$ sieve credit + local BT + sharp closed-form antiderivative $\Psi(y)$ certifies **$L = 124.6 < 125$** at $(A=21, B=44.5, d_1=0.11, d_2=0.20)$ in 100% zero-float exact rational arithmetic (`AST 0/0/0`, `SHA256-16: 8117113f1150e548`).
3. **Universal Lean 4 Audit of `Lemma 7`/`Lemma 8` & Pointwise $\nu$ Bound:** Proves $D < 2R < 2qN_0$ universally and certifies the $\nu \in \{0,1,2\}$ indicator inequality and $L = 124.6 < 125$ parameter checks axiom-free (`GranvilleNoSiegelLinnik125.lean`, 4/4 `0 Classical.choice`).
