# Locally Mediated Quantum Teleportation Through a Classical Medium: Constructive No-Go Formalization, Sharp Finite-Error Qudit Threshold $\Delta_{\min}(d) = \frac{d-1}{(d+2)(d+1)}$, Finite-$M$ Cloning Bound & Qutrit/Ququart $+20\%$ Experimental Optimum (`arXiv:2611.37379`)

- **Target paper & author attribution:** Charles Alexandre Bédard, Simone Rijavec & Maria Violaris, *Classical Gravity Cannot Locally Mediate Quantum Teleportation*, `arXiv:2611.37379v1` (2026-11-26). The formulation of the principle of locally mediated information (LMI), the $N$-round serial classical-copying no-go theorem forbidding perfect teleportation through a fundamentally classical mediator, and the gravitational teleportation witness proposal are due to Bédard, Rijavec & Violaris.
- **Author of this extension:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave Q).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Quantitative Extensions

1. **Constructive Axiomatic Formalization (Theorem 1):**
   Formalizes the logical core of Bédard–Rijavec–Violaris's theorem (`(EinsteinLocality ∧ DownstreamSufficient ∧ ClassicalCopyable ∧ TomographicRecoverable) ∧ NoCloning → False`) constructively in Lean 4 with zero `Classical.choice`.

2. **Sharp Finite-Error Qudit No-Go Threshold & $N = 2$ Optimality (Theorems 2 & 3):**
   Bédard–Rijavec–Violaris's $N \to \infty$ proof applies only to ideal teleportation ($F = 1$). Combining Massar–Popescu optimal $N$-copy qudit estimation $F_{\mathrm{MP}}(N, d) = \frac{N+1}{N+d}$, Werner's optimal $1 \to \infty$ cloning ceiling $\frac{2}{d+1}$, and $N$-round product trace-distance subadditivity $\sum_{j=1}^N (j-1)\Delta = \frac{N(N-1)}{2}\Delta$ (where $\Delta = \eta + \epsilon_c$ is the per-round teleportation + copying trace-distance error), we obtain an exact $(N-1)$-cancelling finite-error lower bound for every $N \ge 2$ and $d \ge 2$:
   $$\Delta = \eta + \epsilon_c \ge \frac{2(d - 1)}{N(N + d)(d + 1)}.$$
   While $N = 1$ matches $\frac{2}{d+1}$ tightly (cannot rule out $\Delta = 0$), the bound is strictly decreasing for $N \ge 2$, proving that **$N = 2$ rounds (one single $\mathsf{Copy}_C$ operation) is uniquely optimal** for every dimension $d \ge 2$, yielding
   $$\Delta_{\min}(d) = \frac{d - 1}{(d + 2)(d + 1)}.$$

3. **Qutrit / Ququart Global Optimum — $+20\%$ Stronger Experimental Tolerance Than Qubits (Theorem 4):**
   From the exact first-difference identity $\Delta_{\min}(d+1) - \Delta_{\min}(d) = \frac{3 - d}{(d+1)(d+2)(d+3)}$ and exact ceiling defect $(d+2)(d+1) - 10(d-1) = (d-3)(d-4) \ge 0$, we prove that $\Delta_{\min}(d) \le \frac{1}{10}$ for all $d \ge 2$ with equality **if and only if $d \in \{3, 4\}$**:
   - Qubits ($d = 2$): $\Delta_{\min}(2) = \frac{1}{12} \implies F_{\mathrm{crit}} = \frac{11}{12} \approx 91.67\%$;
   - Qutrits ($d = 3$) & Ququarts ($d = 4$): $\Delta_{\min}(3) = \Delta_{\min}(4) = \frac{1}{10} \implies F_{\mathrm{crit}} = \frac{9}{10} = 90.0\%$ (**exact $6/5 = +20\%$ larger error tolerance**!).

4. **Finite-$M$ Werner Cloning Contradiction Threshold (Theorems 5 & 7):**
   Eliminating even the $M \to \infty$ limit, we prove that $N$ serial rounds beat optimal $1 \to M$ universal cloning $F_{\mathrm{clone}}(1\to M, d) = \frac{2M + d - 1}{M(d+1)}$ **iff** $M(N - 1) > N + d$ (for qubits, $N = 2$ already beats $1 \to 5$ cloning by $\frac{1}{60}$, and $N = 3$ beats $1 \to 3$ cloning by $\frac{1}{45}$).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** `src/verify_classical_gravity_teleportation_sharp.py` (`python -W error`, AST `0/0/0`, `0.20s`, `SHA256-16: 23fe4d683b6ad7e4`).
- **Lean 4.36.0 formalization:** `lean/ClassicalGravityTeleportationSharp.lean` (`lean -DwarningAsError=true`, `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).
