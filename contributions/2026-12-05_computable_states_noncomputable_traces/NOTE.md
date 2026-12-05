# Cycle #537 (MILESTONE 9,700 thms): Computability of States and Non-Computability of Traces (`arXiv:2611.28337`)

- **Paper:** Christopher J. Eagle (University of Victoria) & Joaquin Cisneros (Appendix), *Computability of states and non-computability of traces* ([arXiv:2611.28337](https://arxiv.org/abs/2611.28337), `math.OA`)
- **Source Audited:** `papers/2611_28337/paper3.tex` (`585` lines, full read)

## Key Mathematical Contributions
1. **Computability of State Spaces (`Thm 1.1`, `Thms 3.3, 3.4`):** Shows a presentation $\boldA^\#$ of a unital $C^*$-algebra is computable **if and only if** the weak$^*$-compact state space $S(\boldA)$ admits a computably compact *evaluative* presentation over $\boldA^\#$, uniformly in a unital index. The forward direction embeds $\Phi: S(\boldA) \hookrightarrow \prod_n \mathbb{D}_n$ (`Lem 3.1` co-c.e. closedness via linearity/positivity/unitality, `Lem 3.2` explicit clamping, `Lem 3.3` joint numerical range density), while the converse recovers $\|a\| = \sqrt{\sup_{\omega \in S(\boldA)} |\omega(a^* a)|}$ and a computable name for $1_\boldA$.
2. **Effective GNS Construction (`Thm 4.3`):** From any computable state $\phi$ on a c.e. presentation $\boldA^\#$, the induced Hilbert space presentation $H_\phi^\#$ and cyclic vector $\eta_\phi(1_\boldA)$ are computable, and every computable $a \in \boldA^\#$ acts as a computable operator $\pi_\phi(a)$ on $H_\phi^\#$ via an exact $2^{-n-1} + 2^{-n-1} = 2^{-n}$ approximation budget.
3. **Non-Computability of Traces & Elliott Invariant (`Thms 1.3–1.4`, `Thm 5.8`, `Props 5.10–5.11`):** While $T(\boldA)$ is always co-c.e. closed (`Prop 5.2`) and computable when $\boldA$ is commutative or monotracial (`Prop 5.3`), Coronel–Eagle's simple AF Bratteli construction ($X_n = p_n, Y_n = q_n - p_n$ encoding $\frac{1+\beta_n}{2} = \frac{p_n}{q_n}$) has $I_p = [\frac{1-\beta}{2}, \frac{1+\beta}{2}]$ for right-c.e. non-computable $\beta \in (0, 1)$, blocking any computably compact evaluative presentation of $T(\boldA)$ and hence any fully computable presentation of $\operatorname{Ell}(\boldA)$ (via effective real rank 0 diagonalization of AF algebras).
4. **Computability of the Unit (`Appendix Prop 6.1`, with J. Cisneros):** Proves $1_\boldA$ is always a computable point of any (right-)c.e. unital presentation $\boldA^\#$ non-uniformly via a fixed $\frac{1}{2}$-close invertible generator $a$ and Neumann-series norm bound $\|a^{-1}\| \le 2$.

## Full TeX Source Audit (`paper3.tex`, `585` lines)
- Verified every rational modulus inequality (`Lem 3.2` clamping lines 241–267, `Thm 3.4` lines 322–336, `Thm 4.3` lines 393–400, `Prop 5.11` lines 538–546, `Prop 6.1` lines 567–577) and the Bratteli eigenvalue trace-range calculation (`Thm 5.8`, line 481).
- Logged minor notation slips:
  - `line 346` (`Thm 3.5`): writes `$\abs{\omega(a)}$` right after naming the attaining state `$\omega_a$`.
  - `lines 375, 384, 392` (`Sec 4`): writes plain `A` instead of `\boldA` and `x \in H` without the `\phi` subscript (`H_\phi`).
  - `line 427` (`Prop 5.3`): refers to `$T(\boldA^\#)$` before equipping `$T(\boldA)$` with a presentation.
  - `line 479` (`Thm 5.8`): simplicity requires $Y_n \ge 1$ infinitely often (which holds automatically because non-computable right-c.e. $\beta \in (0, 1)$ cannot stabilize on $b_n = b_{n-1}$).

## Verification Artifacts
- `verify_computable_states_noncomputable_traces.py`: Pure-stdlib zero-float verifier (`python3 -W error`) using exact `fractions.Fraction` arithmetic on finite $C^*$-algebras ($M_2(\mathbb{Q}(i))$), product metrics $d_X$, clamping formulas, GNS/AFRR0/Neumann error budgets, exact matrix trace cyclicity & self-adjoint discriminant positivity, and multi-stage Coronel–Eagle Bratteli transition matrices confirming $I_p^{(N)} = [\frac{1-b_N}{2}, \frac{1+b_N}{2}]$.
- `ComputableStatesNoncomputableTraces.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`) proving exact Bratteli Markov/eigenvalue identities over `Int`, trace cyclicity & positivity in $M_2(\mathbb{Z})$, self-adjoint distinct-eigenvalue discriminant positivity, geometric series bounds, and all 4 quantitative error budgets (`9,700` cumulative theorems).
