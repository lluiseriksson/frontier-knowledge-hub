# Frontier Radar — Chiral $W$ States: Triple Refutation & Optimal All-$N$ Zero-Leakage Projection (`arXiv:2611.41831v1`)

- **Paper:** Vladimir M. Stojanović, *Symmetry, circulant structure, and local unitary equivalence of chiral $W$ states*, [`arXiv:2611.41831v1`](https://arxiv.org/abs/2611.41831v1) (2026).
- **Contribution Package:** `contributions/2026-12-01_chiral-w-triple-refutation-sos-ceiling-and-all-n-gcd-projection/`

## Key Discoveries & Machine-Verified Artifacts

1. **Triple Exact Refutation & Correction (Exact $\mathbb{Q}(\sqrt{3}, i)$ Matrix Audit + Lean 4):**
   - **Refutation #1 (Abstract & Eq. (22)–(23)):** $X^{\otimes 3}\hat{\chi}X^{\otimes 3} = +\hat{\chi}$ (NOT $-\hat{\chi}$, since $(+1)(-1)(-1)=+1$ and $[U^{\otimes 3},\hat{\chi}]=0$!). Hence $\hat{\chi}\ket{\overline{W}_\pm} = \pm\ket{\overline{W}_\pm}$ and **every** $A_3$-invariant superposition $\mu_1\ket{W_+}+\mu_2\ket{\overline{W}_+}$ is an exact $+1$-eigenstate of $\hat{\chi}$ ($\braket{\psi|\hat{\chi}|\psi} \equiv +1$, NOT $|\mu_1|^2 - |\mu_2|^2$).
   - **Refutation #2 (Prop. 4):** $\mathcal{C}_{\mathrm{NS}} = \mathrm{span}\{\ket{W_+}, \ket{W_-}\}$ is **not** $U^{\otimes 3}$-invariant (exact leakage $|\beta|^2$, reaching 100% under $X^{\otimes 3}, Y^{\otimes 3}$!). The true $U^{\otimes 3}$-invariant code space is the 4D Schur–Weyl sector $\mathcal{H}_{J=1/2}\otimes\mathbb{C}^2_{\mathrm{logical}}$, which simultaneously proves **global $U^{\otimes 3}$-orbit collapse** of the entire $A_3$-invariant manifold $\mu_1\ket{W_+}+\mu_2\ket{\overline{W}_+}$.
   - **Refutation #3 (Full 8D $H_{\mathrm{ring}}$ Spectrum):** Corrects the sign of $J_\chi$ in `eq:H_ring_matrix`/`eq:Ep_ring` ($E_\pm = -2J-J\Delta \pm (2\sqrt{3}D + J_\chi)$ on $\mathcal{H}_1$, $\overline{E}_\pm = -2J-J\Delta \mp (2\sqrt{3}D - J_\chi)$ on $\mathcal{H}_2$), proving that any nonzero $2\sqrt{3}D = \pm J_\chi$ drops an $\mathcal{H}_2$ state below $\mathcal{C}_{\mathrm{NS}}$ by $2|J_\chi|$, and certifying the exact full-space 4D NSS ground-state locus ($D = J_\chi = 0, J > 0, \Delta > -1/2$).
2. **Exact 8-Square Integer SOS Ceiling $4/9$ & All-$N$ $\gcd(m, N) = 1$ Zero-Leakage Dichotomy:**
   - Proves over $\mathbb{Z}[a,b,c]$ (zero calculus, `0 Classical.choice`) the exact 8-square identity certifying $|\braket{W_\pm|\Phi}|^2 \le 4/9$, attained with **zero two-excitation leakage** by $\ket{\Phi^*}$ ($+33.3\%$ above Stojanović's $1/3$ example).
   - Proves for all $N \ge 3$, $1 \le m < N$ that $\tilde{\Pi}_{N,m}(D_m\ket{\psi_\theta}^{\otimes N})$ has zero higher-excitation leakage **iff $\gcd(m, N) = 1$** (surviving Hamming-weight count $= \gcd(m, N)$), giving an $\Omega(N)$-fold speedup $((N-1)/N)^{N-1} > e^{-1}$ vs $1/N$, alongside the all-$N$ Schur–Weyl noiseless qudit $\mathbb{C}^{N-1}$ scaling.
3. **Verification:** Python exact-$\mathbb{Q}(\sqrt{3}, i)$ (`AST 0/0/0`, `SHA256-16: a919dc1de1f9fde7`) + Lean 4.36.0 (`ChiralWSchurWeylOptimalProjection.lean`, 5/5 headline theorems, `0 Classical.choice`).
