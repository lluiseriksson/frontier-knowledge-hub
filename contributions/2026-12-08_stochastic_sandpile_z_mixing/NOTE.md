# Driven-Dissipative Stochastic Sandpile on $\mathbb{Z}$: Signed Harmonic Eigenfunctions, $3/5$ Spectral Bound & $4 \mid m$ Degeneracy (Cycle #1485)

- **Source paper:** `arXiv:2612.07571` (*Stochastic sandpile on $\mathbb{Z}$ mixes in linear time*, Concetta Campailla, Robin Kaiser, Ecaterina Sava-Huss, Julia Überbacher)
- **Verification suite:** [verify_stochastic_sandpile_z_mixing.py](verify_stochastic_sandpile_z_mixing.py) (exact `fractions.Fraction` Markov transition matrices $P_m$ & signed harmonic recurrences, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [StochasticSandpileZMixing.lean](lean/StochasticSandpileZMixing.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For the driven-dissipative stochastic (Manna) sandpile on the interval $I_m = \{1, \dots, m-1\}$ with sinks at $\{0, m\}$ and transition operator $P_m$ on stable states $\Sigma_m = \{0,1\}^{I_m}$:

1. **Signed Harmonic Pairs & Exact Multiplicative Eigenfunctions (Theorem 1.1(i)):**
   Every sign vector $\delta : I_m \to \{-1, 1\}$ determines a unique signed harmonic function $h_\delta(0)=h_\delta(m)=1$, $h_\delta(x) = \delta(x)\frac{h_\delta(x-1)+h_\delta(x+1)}{2}$, whose multiplicative observable $f_\delta(\eta) = \prod_{x\in I_m} h_\delta(x)^{\eta(x)}$ is invariant in expectation under stochastic topplings ($\mathbb{E}[f_\delta(\eta^\circ)] = f_\delta(\eta)$ via optional stopping) and forms an exact eigenfunction $P_m f_\delta = \lambda_\delta f_\delta$ with eigenvalue $\lambda_\delta = \frac{1}{m+1}\sum_{x=0}^m h_\delta(x)$.

2. **Sharp Spectral Gap $[-\frac{1}{3}, \frac{3}{5}]$ (Propositions 1 & 2):**
   Passing to $u_\delta(x) = \frac{1 - h_\delta(x)}{2} \ge 0$ yields piecewise-affine segments between minus sites ($\sum_{x=0}^m u_\delta(x) = \frac{1}{2}\sum_{i=0}^k a_i (u_\delta(n_i) + u_\delta(n_{i+1}))$), enforcing $-\frac{1}{3} \le \lambda_\delta \le \frac{3}{5}$ for all $\delta \not\equiv 1$. The two-minus boundary family $\delta(1)=\delta(2)=-1$ attains $\lambda_\delta = \frac{3m^2 - 9m + 4}{(m+1)(5m-12)} = \frac{3}{5} - \frac{8(3m-7)}{5(m+1)(5m-12)} \to \frac{3}{5}$.

3. **$4 \mid m$ Spectral Degeneracy vs. $4 \nmid m$ Completeness (Proposition 3 & Lemma):**
   When $m = 4q$, placing a single minus at $x=1$ gives $h_\delta(x) = \frac{4x - m - 4}{3m - 4}$ with $h_\delta(q+1) = 0$, collapsing $\delta$ and $\delta' = \delta \cdot (-1)^{\mathbf{1}_{q+1}}$ to the same observable ($|\{f_\delta\}| < 2^{m-1}$), whereas $4 \nmid m$ forbids interior zeroes ($\prod_{x \in I_m} h_\delta(x) \neq 0$) and makes $\{f_\delta\}$ a complete basis of $\mathbb{R}^{\Sigma_m}$.
