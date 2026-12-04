# Cycle #387 (6,700 MILESTONE) — arXiv:2612.06154: TEMPLE — Coarse and Uniform Local Linear Embeddings of Persistence Measures

- **Authors:** Pramita Bagchi, Sushovan Majhi, Atish Mitra, Gary Shiu, and Žiga Virk
- **Target:** `arXiv:2612.06154` (`cs.CG`) — *TEMPLE: Coarse and Uniform Local Linear Embeddings of Persistence Measures, and Which Windows Detect a Difference*
- **Contribution Directory:** `contributions/2026-12-04_temple_persistence_embeddings/`
- **Verifier:** `verify_temple_persistence_embeddings.py` (pure Python stdlib, **zero floats**, exact `Fraction` linear-programming/Hungarian optimal partial transport $\OT$, McShane–Whitney dual potentials, nodal-basis decompositions, and `10^{30}` integer-scaled `isqrt` interval bounds)
- **Formalization:** `TemplePersistenceEmbeddings.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Amplitude Lemma & Exact Transshipment Duality (`Lem. lem:amplitude`, `(F1)`):**
   - Exact brute-force/LP solver over `Fraction` for $\OT(\mu,\nu)$ and threshold-clamped cost $\mathrm{OT}^{(A)}(\mu,\nu)$ across multi-point persistence diagrams in $\mathcal{D}_n$, verifying $\mathrm{OT}^{(A)} \ge \min(t, A)$ and $\mathrm{OT}^{(t)} = t$.
   - Constructed exact McShane–Whitney dual potential $\tilde f(z)$ clamped to $[-t, t]$, verifying $1$-Lipschitzness, diagonal vanishing, $\|\tilde f\|_\infty \le t$, and $\int \tilde f\,d(\nu-\mu) = t = \OT(\mu,\nu)$ identically in `Fraction`.
2. **Dyadic Pyramid Nodal Expansion & Two-Sided Bounds (`Lem. lem:nodal`, `Lem. lem:trunc`, `Thm. thm:pyramid`, `Prop. prop:band`):**
   - Verified nodal identity $N_c = \frac{2}{r}\varphi_{c,r/2}$ and $N_p = \frac{1}{r}(\varphi_{p,r}-\sum_{c\sim p}\varphi_{c,r/2})$, partition of unity $\sum_q N_q = 1$, kept/dropped node vanishing $\tilde I_{j+1} f(x_{\mathrm{drop}}) = 0$, truncation error $|f - \tilde I_j f| \le \frac{3}{2}r_j$, overlap $\le 4$ per level, `21` coefficient cap, and two-sided $\frac{1}{21}(\OT - 2\int\min(\delta,2\rho_0)d|\xi|) \le \|\Delta\|_{\mathcal{P}} \le 4(I+1)\OT$ across exact rational transport instances.
3. **TEMPLE Coarse/Uniform Gauges & Obstructions (`Thm. thm:uniform`, `Prop. prop:forced`):**
   - Exact rational gauge verification of TEMPLE weights `w_i = c/(1+i^2)` (`c = tanh(pi)/pi`), upper bound $4(2n)^{1-1/p} W_p$, and `Prop. prop:forced(c)` affine-hat separation failure vs ridge-hat separation on `{x, x}` vs `{x+e, x-e}`.
4. **Sharp Sliced Wasserstein Constant `4\sqrt{2}/\pi` (`Prop. prop:swupper`, `Rem. rem:swchecks`):**
   - Zero-float `isqrt` + rational series verification of $\frac{4\sqrt2}{\pi} \in (1.800632, 1.800633)$ and $\frac{2\sqrt2}{\pi} \in (0.900316, 0.900317)$, plus exact integral evaluation of parallel-to-diagonal convergence $\SW/\eps \to 4\sqrt2/\pi$ (`1.7556, 1.7961, 1.8002, 1.8006` at $\eps = 10^{-1}\dots 10^{-4}$).
5. **Ladder Minimax Depth, Decomposition & Pruned Ladder Factor (`Lem. lem:ladder`, `Thm. thm:two`, `Cor. cor:ot`, `Prop. prop:coh`, `Thm. thm:pruned`):**
   - Verified exact `Fraction` minimax depth $\kappa_0 = (1-s/2)/(1+s/2)$ ($1/3$ at $s=1$, $1/7$ at $s=1.5$), `thm:two` bookkeeping identity $\frac{\theta o}{\zeta K}\int \varphi^* d|\xi|$, `prop:coh` block cancellation ceiling $\sigma/(r-2\sigma)$, and `thm:pruned` factor `16` at `(s=1, kappa*=1/3, lambda*=2)`.
6. **Whitney Disk Geometry, Sharp Constants & Chord Crossings (`Lem. lem:disk-mass`, `Thm. thm:disk-upper`, `Thm. thm:disk-one`, `Lem. lem:disk-cross`):**
   - Verified zero-float integer intervals for $c_0 = 4\pi(\sqrt2-1) \approx 5.205$, $2\sqrt2\pi \approx 8.886$, $c_1 = 2\sqrt2\pi/(3(5\sqrt2+6)) \approx 0.227$, local limit $(2-\sqrt2)\pi/(1+n(n-1))$, and chord crossing interval count $\le 4m(m-1)+2m+1$.
