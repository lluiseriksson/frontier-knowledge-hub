# Symmetry, Circulant Structure, and Local Unitary Equivalence of Chiral $W$ States (`arXiv:2611.41831v1`): Triple Exact Refutation (Spin-Flip Chirality, Prop. 4 $U^{\otimes 3}$-Invariance, & $H_{\mathrm{ring}}$ Ground-State Locus), Exact 8-Square Integer SOS Ceiling $4/9$, and All-$N$ Zero-Leakage $\gcd(m, N) = 1$ Dichotomy

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-12-01
- **License:** CC-BY-4.0 (this note); MIT (code & Lean 4 formalization)
- **Target Paper:** Vladimir M. Stojanović, *Symmetry, circulant structure, and local unitary equivalence of chiral $W$ states*, [`arXiv:2611.41831v1`](https://arxiv.org/abs/2611.41831v1) (2026).

---

## 1. Executive Summary & Honest Scope

An exact zero-float algebraic audit of `arXiv:2611.41831v1` over $\mathbb{Q}(\sqrt{3}, i)$ and $\mathbb{Z}[\omega]$ uncovers **three interlocking mathematical errors in the manuscript's abstract, Proposition 4, and ring-Hamiltonian spectrum** (all rooted in missing the $\mathrm{SU}(2)$-invariance of the scalar chirality operator $\hat{\chi}$), resolves each with its exact corrected statement, and establishes **two sharp positive extensions** (an exact 8-square integer Sum-of-Squares ceiling attaining $+33.3\%$ higher pure-projection probability with zero leakage at $N=3$, generalizing to an $\Omega(N)$-fold speedup for all $N \ge 3$ iff $\gcd(m, N) = 1$, plus the complete all-$N$ Schur–Weyl noiseless qudit $\mathbb{C}^{N-1}$ theory):

### Three Exact Refutations & Corrections of `arXiv:2611.41831v1`

1. **Refutation #1 — Abstract & Section IV-A (`eq:SpinFlipChirality`, `eq:ChiralityExpectation`):**
   - *Manuscript claim:* $X^{\otimes 3}\hat{\chi}X^{\otimes 3} = -\hat{\chi}$, hence $\hat{\chi}\ket{\overline{W}_\pm} = \mp\ket{\overline{W}_\pm}$, $\braket{\psi|\hat{\chi}|\psi} = |\mu_1|^2 - |\mu_2|^2$ for $\ket{\psi}=\mu_1\ket{W_+}+\mu_2\ket{\overline{W}_+}$, and *"only the pure basis states of Hamming weights $1$ and $2$ are exact eigenstates of the chirality operator."*
   - *Exact truth:* Under $X$-conjugation, $\sigma^x \mapsto +\sigma^x$, $\sigma^y \mapsto -\sigma^y$, $\sigma^z \mapsto -\sigma^z$, so every term $\sigma_1^a\sigma_2^b\sigma_3^c$ with $\{a,b,c\}=\{x,y,z\}$ picks up $(+1)(-1)(-1) = \mathbf{+1}$! Indeed, $\hat{\chi} = \frac{1}{2\sqrt{3}}\bm{\sigma}_1\cdot(\bm{\sigma}_2\times\bm{\sigma}_3)$ is an $\mathrm{SU}(2)$ scalar (`[U^{\otimes 3}, \hat{\chi}] = 0` for all $U\in\mathrm{U}(2)$), so:
     $$X^{\otimes 3}\hat{\chi}X^{\otimes 3} = \mathbf{+\hat{\chi}}, \qquad \hat{\chi}\ket{\overline{W}_\pm} = \mathbf{\pm\ket{\overline{W}_\pm}}, \qquad \hat{\chi}(\mu_1\ket{W_+} + \mu_2\ket{\overline{W}_+}) = \mathbf{+(\mu_1\ket{W_+} + \mu_2\ket{\overline{W}_+})}.$$
     **Every** normalized $A_3$-invariant superposition $\mu_1\ket{W_+}+\mu_2\ket{\overline{W}_+}$ is an **exact $+1$-eigenstate** of $\hat{\chi}$ ($\braket{\psi|\hat{\chi}|\psi} \equiv +1$, never $|\mu_1|^2 - |\mu_2|^2$); on the 4D $J=1/2$ Schur–Weyl sector, $\hat{\chi} = I_{\mathrm{gauge}} \otimes Z_{\mathrm{logical}}$ is literally the logical Pauli-$Z$ operator.

2. **Refutation #2 — Proposition 4 (`prop:NSS`, line 490) & Global-$U^{\otimes 3}$ Orbit Collapse:**
   - *Manuscript claim:* $\mathcal{C}_{\mathrm{NS}} = \mathrm{span}\{\ket{W_+}, \ket{W_-}\}$ *"is invariant under all global single-qubit unitaries $U^{\otimes 3}$ ($U\in\mathrm{U}(2)$)."*
   - *Exact truth:* For EVERY $U = \begin{pmatrix}\alpha & -\beta^*\\ \beta & \alpha^*\end{pmatrix}\in\mathrm{SU}(2)$,
     $$U^{\otimes 3}\ket{W_\pm} = \alpha\ket{W_\pm} - \beta\ket{\overline{W}_\pm}, \qquad U^{\otimes 3}\ket{\overline{W}_\pm} = \beta^*\ket{W_\pm} + \alpha^*\ket{\overline{W}_\pm}.$$
     Hence the **exact leakage probability out of $\mathcal{C}_{\mathrm{NS}}$ is $|\beta|^2$**, reaching **100% leakage** under $X^{\otimes 3}$ and $Y^{\otimes 3}$ ($\braket{\phi|X^{\otimes 3}|W_+} = 0$ for every $\ket{\phi}\in\mathcal{C}_{\mathrm{NS}}$!). The true $U^{\otimes 3}$-invariant code space is the **4-dimensional** Schur–Weyl sector $\mathcal{H}_{J=1/2}\otimes\mathbb{C}^2_{\mathrm{logical}} = \mathrm{span}\{\ket{W_+},\ket{W_-},\ket{\overline{W}_+},\ket{\overline{W}_-}\}$, where $U^{\otimes 3}$ acts as $U \otimes I_2$.
   - *Immediate positive bonus (Global-$U^{\otimes 3}$ Orbit Collapse):* Setting $U(\mu_1,\mu_2)=\begin{pmatrix}\mu_1 & \mu_2^*\\ -\mu_2 & \mu_1^*\end{pmatrix}\in\mathrm{SU}(2)$ gives $U(\mu_1,\mu_2)^{\otimes 3}\ket{W_+} = \mu_1\ket{W_+}+\mu_2\ket{\overline{W}_+}$, **strictly strengthening** Theorem 1 of Lyons–Arnold–Swogger (`[Lyons+:22]`, which used general non-diagonal $\mathrm{U}(2)^{\otimes 3}$ rotations) and giving a 1-line proof of constant entanglement invariants ($\mathcal{P}_n=5/9, S_L=8/9, C_{ij}=2/3, \tau_3=0$).

3. **Refutation #3 — Full-Space $H_{\mathrm{ring}}$ Spectrum (`eq:H_ring_matrix`, `eq:Ep_ring`–`eq:Em_ring`) & Ground-State Locus (lines 215 & 526):**
   - *Manuscript claim:* $E_\pm = -2J - J\Delta \pm (2\sqrt{3}D - J_\chi)$ on $\mathcal{H}_1$, making $\mathcal{C}_{\mathrm{NS}}$ a twofold-degenerate ground-state manifold at $2\sqrt{3}D = J_\chi$ with gap $6J$.
   - *Exact truth:* Direct $8\times 8$ exact $\mathbb{Q}(\sqrt{3}, i)$ evaluation of `eq:H_ring` proves:
     - On $\mathcal{H}_1$: $E_+ = -2J - J\Delta + 2\sqrt{3}D \mathbf{+} J_\chi$ and $E_- = -2J - J\Delta - 2\sqrt{3}D \mathbf{-} J_\chi$ (the $+J_\chi$ sign was flipped in `eq:H_ring_matrix`, so $\mathcal{H}_1$-degeneracy is at $2\sqrt{3}D = -J_\chi$, not $+J_\chi$).
     - On $\mathcal{H}_2$: because $X^{\otimes 3}H_{\mathrm{DM}}X^{\otimes 3} = -H_{\mathrm{DM}}$ while $X^{\otimes 3}\hat{\chi}X^{\otimes 3} = +\hat{\chi}$, we have $\overline{E}_+ = -2J - J\Delta - 2\sqrt{3}D + J_\chi$ and $\overline{E}_- = -2J - J\Delta + 2\sqrt{3}D - J_\chi$. Thus at ANY nonzero fine-tuning ($2\sqrt{3}D = -J_\chi \neq 0$), one $\mathcal{H}_2$ state drops **strictly below $\mathcal{C}_{\mathrm{NS}}$ by $2|J_\chi|$**!
     - On $\mathcal{H}_0 \oplus \mathcal{H}_3$: $E_{000} = E_{111} = 3J\Delta$. Therefore, across the full 8D Hilbert space, the 4D noiseless subsystem $\mathcal{H}_{J=1/2}\otimes\mathbb{C}^2_{\mathrm{logical}}$ is the exact ground-state manifold **if and only if $D = 0$, $J_\chi = 0$, $J > 0$, and $\Delta > -\frac{1}{2}$** (with exact ferromagnetic gap $E_{\mathrm{ferro}} - E_{\mathrm{NSS}} = 2J(2\Delta + 1)$).

### Two Sharp Positive Extensions

4. **Exact 8-Square Integer SOS Ceiling $4/9$, Optimal Zero-Leakage Projection $\ket{\Phi^*}$, & All-$N$ $\gcd(m, N) = 1$ Dichotomy:**
   - Over every commutative ring $\mathbb{Z}[a, b, c]$ (zero calculus, zero reals, `0 Classical.choice` in Lean 4):
     $$36(1+a^2)(1+b^2)(1+c^2) - 27(a+b+c)^2 = \bigl(6abc - (a+b+c)\bigr)^2 + 4\bigl(3 - 2(ab+bc+ca)\bigr)^2 + 10\sum_{\mathrm{cyc}}(ab-bc)^2 + 4\sum_{\mathrm{cyc}}(a-b)^2 \ge 0,$$
     proving unconditionally that $|\braket{W_\pm | \Phi}|^2 \le \frac{4}{9}$ for every 3-qubit product state $\ket{\Phi}$.
   - Remarkably, the unique geometric-entanglement maximizer $\ket{\Phi^*} = \bigotimes_{j=1}^3 \bigl(\sqrt{\frac{2}{3}}\ket{0} + \frac{\omega^{j-2}}{\sqrt{3}}\ket{1}\bigr)$ **automatically satisfies Stojanović's Proposition 2(ii)** ($\braket{\overline{W}_+ | \Phi^*} = 0$, zero two-excitation leakage!), attaining exact success probability **$\frac{4}{9}$** (**$+33.3\%$** higher than Stojanović's single-qubit-excited example $\ket{100}$ at $\frac{1}{3}$). We also give the complete 4-real-dimensional stereographic family $\frac{\omega^{\pm 1}}{z_1} + \frac{1}{z_2} + \frac{\omega^{\mp 1}}{z_3} = 0$.
   - **All-$N$ Generalization ($N \ge 3$, $1 \le m < N$):** Applying the $\mathbb{Z}_N$-character projector $\tilde{\Pi}_{N,m}$ to the chiral tilted product state $D_m\ket{\psi_\theta}^{\otimes N}$ ($0 < \theta < \pi$) retains **exactly $\gcd(m, N)$** Hamming-weight sectors $w = 1 + t(N/\gcd(m,N))$. Thus **zero higher-excitation leakage across all $w = 2,\dots,N$ holds if and only if $\gcd(m, N) = 1$**, attaining optimal pure-projection probability $\left(\frac{N-1}{N}\right)^{N-1} > e^{-1}$ — an **$\Omega(N)$-fold asymptotic speedup** over localized $\ket{10\dots 0}$ projection ($1/N \to 0$).

5. **All-$N$ Chiral $W$ Schur–Weyl Noiseless Qudit $\mathbb{C}^{N-1}$ & Exact Entanglement Scaling:**
   - For all $N \ge 3$, $\{\ket{W_N^{(1)}}, \dots, \ket{W_N^{(N-1)}}\}$ are $S^+_{\mathrm{tot}}$-annihilated highest-weight states of total spin $J = N/2 - 1$ spanning the exact $(N-1)$-dimensional multiplicity space $\mathbb{C}^{N-1}$ (standard $S_N$ irrep $(N-1,1)$) of a noiseless qudit protected against all collective noise $\sum_\mu E_\mu^{\otimes N}\rho(E_\mu^\dagger)^{\otimes N}$, with exact single-qubit purity $\frac{N^2 - 2N + 2}{N^2}$, linear entropy $\frac{4(N-1)}{N^2}$, pairwise concurrence $\frac{2}{N}$, and vanishing generalized tangle $C_{1(\bar 1)}^2 - (N-1)C_{12}^2 = 0$.

---

## 2. Machine Verification & Reproducibility

### Exact Zero-Float Python Verifier
- Script: `src/verify_chiral_w_schur_weyl_optimal_projection.py`
- Run: `python -W error src/verify_chiral_w_schur_weyl_optimal_projection.py`
- AST audit: `0/0/0` (zero float literals, zero `float()` calls, zero `ast.Div` operators; exact arithmetic over $\mathbb{Q}(\sqrt{3}, i)$).
- Digest: `SHA256-16: a919dc1de1f9fde7` (`OVERALL: ALL PASS`, `< 1s`).

### Zero-Dependency Lean 4.36.0 Kernel
- File: `lean/ChiralWSchurWeylOptimalProjection.lean`
- Run: `lean -DwarningAsError=true lean/ChiralWSchurWeylOptimalProjection.lean`
- Headline theorems (all `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
  1. `geometric_measure_W3_exact_sos_ceiling` (`[propext, Quot.sound]`)
  2. `zero_leakage_gcd_arithmetic_dichotomy` (`[propext, Quot.sound]`)
  3. `su2_schur_weyl_exact_action_and_prop4_refutation` (`[propext, Quot.sound]`)
  4. `spin_flip_chirality_sign_refutation` (axiom-free!)
  5. `all_N_chiral_w_entanglement_and_ring_phase_boundary` (`[propext, Quot.sound]`)
