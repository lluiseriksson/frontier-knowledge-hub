# Exact Zero-Float Verification of `arXiv:2612.05730` — Perfect Secrecy under Quantum Key Reuse

Source paper: `arXiv:2612.05730` (`CT_PRX_Final_toArxiv.tex`, *Perfect Secrecy under Quantum Key Reuse: Copy Thresholds, Onset, and Noise*).

## Verified Statements and Exact Algebraic/Rational Formulations

1. **Derived Parameters & Exact Cyclotomic $K$-Phase Twirl (`def:derived`, `lem:ladder`, `lem:survival`, `lem:comb`, `thm:threshold`)**
   - For encoding charge $g \ge 1$ and $K \ge 2$ uniform phase keys $\theta_k = 2\pi k / K$, the effective phase period is $d_0 = K / \gcd(K, g)$, $L = \operatorname{lcm}(K, g) = g d_0$, copy threshold $t_{\max} = d_0 - 1$, and phase-key redundancy $f = K / d_0 = \gcd(K, g)$ (coprime $g,K$ maximizes $d_0 = K$, eliminating the $1 - d_0/K$ key waste).
   - Every character sum $S(n_r - n_s) = \frac{1}{K} \sum_{k=0}^{K-1} z^{k g (r-s)}$ is computed in the exact cyclotomic ring $\mathbb{Q}[z]/(\Phi_K(z))$ and verified to equal $1$ iff $d_0 \mid (r-s)$ and $0$ otherwise, giving $\sigma_t(\phi) = \omega_t$ identically for all $t < d_0$ and unbalanced $p \in (0,1)$.

2. **All-$t$ Trace Distance, Congruence-Class Rank-2 Decomposition, & $t=d_0$ Onset (`cor:erasure`, `thm:allt`, `cor:onward`, `rem:discipline`)**
   - Using exact Pythagorean unit-circle points $e^{i\delta/2} = \frac{1-u^2}{1+u^2} + i\frac{2u}{1+u^2}$ ($u \in \mathbb{Q}$), each congruence block $\sigma_t^{(c)}(\phi_1) - \sigma_t^{(c)}(\phi_2)$ ($c \in \{0,\dots,d_0-1\}$) has zero trace, zero all-$3 \times 3$ principal/symmetric invariants (rank $\le 2$), and exact eigenvalue square
     $$\lambda_c^2 = q_c^2 - |a_c(\delta)|^2 = 4 \sum_{\substack{r < s \\ r \equiv s \equiv c \pmod{d_0}}} b_r b_s \sin^2\!\left(\frac{(r-s)\delta}{2}\right).$$
   - At $t = d_0$, only $(r,s) = (0, d_0)$ survives in class $c=0$, yielding $\Delta_{d_0} = 2 [p(1-p)]^{d_0/2} |\sin(d_0 \delta / 2)|$ ($= 2^{1-d_0}|\sin(d_0\delta/2)|$ when $p=1/2$) and heralded erasure probability $\epsilon = p^{d_0} + (1-p)^{d_0}$.
   - For $g=2, K=5$ ($d_0=5$), $t=10$, $p=1/2$, $\delta=\pi$, exact integer square-root bounds verify $\Delta_{10} \in (0.509, 0.511)$ matching the paper's `0.5099`.

3. **Exact Half-Secrecy Copy Thresholds $t_{1/2}$ (`cor:g2`, `rem:discipline`)**
   - Using exact rational upper/lower `isqrt` brackets at denominator $10^{24}$, for $g=1, p=1/2, \delta=\pi$ across $K=2,\dots,14$, $\Delta_{t_{1/2}-1} < \frac{1}{2} \le \Delta_{t_{1/2}}$ reproduces `[2, 4, 7, 10, 15, 20, 25, 32, 39, 47, 56, 66, 76]` bit-for-bit.

4. **Phase-Key Fejér Positivity, Minimal Key Cost, & General Ancilla Bounds (`thm:phasekey`, `prop:price`, `cor:uniform`, `thm:generalkey`)**
   - Symbolic verification in $\mathbb{Q}[w, w^{-1}]$ confirms $\frac{1}{t+1}\left|\sum_{q=0}^t w^q\right|^2 = \sum_{q=-t}^t \left(1 - \frac{|q|}{t+1}\right) w^q$ and unique saturation $W(z_0) = \frac{1}{t+1}$ for uniform $(t+1)$-gon keys vs generic Choi-rank lower bound $(t+1)^2$.

5. **Dephasing Asymmetry, $N$-Round Repetition, Reference Crib, & Hardware Pedestals (`prop:noise`, `cor:asym`, `prop:repeat`, `prop:crib`, `rem:detect`, `sec:demo`)**
   - Verifies dephasing suppression ratio $\le (\eta/2)^{d_0-1}$, Bernoulli onset $1 - (1-\epsilon)^N \le N\epsilon$, known-reference trace distance $\frac{1}{2}|\sin(\delta/2)|$ ($d_0 \ge 3$) vs $|\sin(\delta/2)|$ ($d_0=2$), even-rung parity pedestals $2^{-t}\binom{t}{t/2} \in \{\frac{1}{2}, \frac{3}{8}, \frac{5}{16}, \frac{35}{128}\}$, and $K=5$ vs $K=3$ herald probabilities ($1/16$ vs $1/4$) and $4^{d_0-1}$ parity scaling.

## Machine-Checked Artifacts
- Python verifier (`-W error`, pure `int`/`Fraction`/cyclotomic, zero floats): [`verify_quantum_key_reuse.py`](verify_quantum_key_reuse.py)
- Machine-readable certificate: [`cert_quantum_key_reuse.json`](cert_quantum_key_reuse.json)
- Constructive Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`): [`QuantumKeyReuse.lean`](QuantumKeyReuse.lean)
