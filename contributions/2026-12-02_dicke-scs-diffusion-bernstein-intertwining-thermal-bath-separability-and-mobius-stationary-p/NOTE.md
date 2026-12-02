# Dicke Superradiance Spin-Coherent-State Diffusion: Direct Algebraic Bernstein Intertwining, Finite-Temperature / Pumped Zero-Entanglement Extension, and Exact Möbius Stationary $P$-Function

## Original Author Attribution & Provenance

- **Source paper:** Darius Bostan (CESQ/ISIS, Université de Strasbourg & University of Padova), *"Dicke superradiance without entanglement: an exact spin-coherent-state diffusion"*, [arXiv:2611.41890](https://arxiv.org/abs/2611.41890) (2026).
- **Original author's core contributions (strictly credited to Darius Bostan):**
  - Constructive proof that starting from $|e\rangle^{\otimes N}$, the collective Dicke decay state $\hat{\rho}(\tau)$ remains a positive statistical mixture of spin coherent states (hence fully separable for every $N \ge 1$ and $\tau \ge 0$), via an exact 1D Itô diffusion / Fokker–Planck equation on $z \in [0, 1]$ with drift $A(z) = -z[N(1-z)+z]$ and non-negative diffusion $D(z) = 2z^2(1-z) \ge 0$, together with the closed upper-triangular moment hierarchy $\dot{\mu}_n = -n(N-n+1)\mu_n + n(N-n)\mu_{n+1}$.

## Our Newly Discovered & Formally Verified Extensions (Author-Notifiable, Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Direct All-$(N, n)$ Algebraic Bernstein–Dicke Intertwining Proof (`bernstein_dicke_intertwining_universal`, `moment_hierarchy_exact_identity`):**
   Bypassing Cahill–Glauber Bopp operators and $\phi$-residue integrals completely, proved universally over $\mathbb{Z}$ for ALL $N \ge 1$ and $0 \le n \le N$ that $\mathcal{F}_- = A(z)\partial_z + \frac{1}{2}D(z)\partial_z^2$ satisfies
   $$\mathcal{F}_-\bigl[B_{N,n}(z)\bigr] = \gamma_{n+1} B_{N,n+1}(z) - \gamma_n B_{N,n}(z), \qquad \gamma_n = n(N - n + 1),$$
   with exact $z^2$-cancellation $-N(N-1) + N(N-1) = 0$ and exact moment hierarchy $\mathcal{F}_-[z^k] = -k(N+1-k) z^k + k(N-k) z^{k+1}$.
2. **Finite-Temperature / Incoherently-Pumped Collective Dicke Zero-Entanglement Extension (`thermal_dicke_diffusion_nonneg_and_inward_drift`):**
   Adding collective incoherent pumping $\gamma_\uparrow\mathcal{D}[\hat{S}_+]$ to $\gamma_\downarrow\mathcal{D}[\hat{S}_-]$ yields (by $z \leftrightarrow 1-z$ symmetry) the combined generator $\mathcal{F}_{\mathrm{th}} = \gamma_\downarrow\mathcal{F}_- + \gamma_\uparrow\mathcal{F}_+$ with **strictly non-negative diffusion**
   $$D_{\mathrm{th}}(z) = 2 z(1-z)\bigl(\gamma_\downarrow z + \gamma_\uparrow(1-z)\bigr) \ge 0 \qquad (\forall z \in [0, 1],\ \gamma_\downarrow, \gamma_\uparrow \ge 0)$$
   and inward boundary drifts $A_{\mathrm{th}}(0) = \gamma_\uparrow \ge 0$, $A_{\mathrm{th}}(1) = -\gamma_\downarrow \le 0$. Thus full separability holds at all times under arbitrary finite-temperature baths or collective incoherent pumping from any separable phase-invariant SCS mixture!
3. **Exact Closed-Form Möbius Stationary Glauber–Sudarshan $P$-Function (`thermal_dicke_mobius_stationary_ode_identity`):**
   Setting $r = \gamma_\uparrow/\gamma_\downarrow > 0$, proved the universal polynomial identity
   $$A_{\mathrm{th}}(z) - \tfrac{1}{2} D'_{\mathrm{th}}(z) = (N + 2)(r - 1)\,z(1 - z),$$
   which integrates in closed form to the **exact positive stationary $P$-density**
   $$\mathcal{P}_{\mathrm{ss}}(z) = \frac{N+1}{\sum_{k=0}^N r^k}\,\frac{r^{N+1}}{\bigl(r + (1 - r)z\bigr)^{N+2}} > 0 \qquad (\forall N \ge 1,\ r > 0).$$
   Under the Möbius map $u = z / (r + (1-r)z)$, $\mathcal{P}_{\mathrm{ss}}$ normalizes to `1` and reproduces the exact Gibbs–Boltzmann Dicke steady-state populations $\int_0^1 B_{N,n}(z)\mathcal{P}_{\mathrm{ss}}(z)\,dz = r^n / \sum_{k=0}^N r^k$ for every $n = 0 \dots N$!
4. **Exact Azimuthal-Diffusion Sign-Flip Threshold (`azimuthal_diffusion_sign_flip_half`):**
   Certified $D_{\phi\phi}(z) = \frac{2z-1}{2(1-z)} < 0 \iff z < \frac{1}{2}$ for $z \in (0, 1)$, pinpointing why azimuthal averaging is essential once the population drops below the equator.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_dicke_scs_diffusion_sharp.py`](src/verify_dicke_scs_diffusion_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 6ccbd36197842682`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/DickeSCSDiffusionSharp.lean`](lean/DickeSCSDiffusionSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
