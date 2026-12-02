# Wave BL-1: Constructive Resolution of Open Problem 2 (Exact $m$-Copy CPTP Escape from the Entangled-Input Block-Encoding Tax) for Dyson–Carleman Fluid PDE Circuits (`arXiv:2612.02172`)

- **Original Paper:** Mehul Pandita, Soumyadip Das, Frédéric Cadet, and Jingbo B. Wang, *Dyson–Carleman Circuits and Complex-Singularity Barriers for Viscous Fluid PDEs*, `arXiv:2612.02172` (2026).
- **Attribution & Provenance:** All original Dyson–Carleman compilation results (`thm:compilation`), the 2-copy operator-norm block-encoding floor and entangled-input separation (`thm:floor`, `rem:cptp`, $\sqrt{3}$ for 1D Burgers, $\sqrt{8/3}$ for 2D Navier–Stokes), the complex-singularity wall (`thm:wall`, `thm:nogo`), and Open Problem 2 (*Escaping the Entangled-Input Block-Encoding Tax*) belong strictly to Pandita, Das, Cadet, and Wang (`arXiv:2612.02172`). The universal $m$-copy symmetric-subspace CPTP instrument, exact 2-mode hierarchy, and 1D Burgers $\mathbb{Z}_4$ 3-copy closed-form breakthrough below are our independent verified contributions.

## Executive Summary of New Verified Results

In Open Problem 2, Pandita et al. ask whether multi-copy ($m > 2$) protocols can reduce the per-collision subnormalization of a symmetric bilinear PDE map $B : \mathcal{H}^{\otimes 2} \to \mathcal{H}_{\mathrm{out}}$ below the 2-copy operator-norm floor $\|B\|_{\mathrm{op}}$ toward the physical injective norm $\|B\|_{\mathrm{inj}}$. We answer this **affirmatively and constructively** with exact tight characterization:

1. **Universal $m$-Copy Symmetric-Subspace CPTP Instrument $\mathcal{E}_m$:**
   For every copy number $m \ge 2$, define the explicit partial-trace Kraus instrument
   $$\mathcal{E}_m(\rho) := \alpha_m^{-2}\,\mathrm{Tr}_{3,\dots,m}\!\Big[\big(B \otimes I^{\otimes(m-2)}\big)\,\Pi_{\mathrm{Sym}^m}\,\rho\,\Pi_{\mathrm{Sym}^m}\,\big(B^\dagger \otimes I^{\otimes(m-2)}\big)\Big].$$
   - $\mathcal{E}_m$ is completely positive, agrees **identically** with $\alpha_m^{-2} |B(\psi^{\otimes 2})\rangle\langle B(\psi^{\otimes 2})|$ on every pure product input $(|\psi\rangle\langle\psi|)^{\otimes m}$, and is trace-non-increasing **if and only if**
     $$\alpha_m \ge \alpha_m^*(B) := \left\|\Pi_{\mathrm{Sym}^m}\big(B^\dagger B \otimes I^{\otimes(m-2)}\big)\Pi_{\mathrm{Sym}^m}\right\|_{\mathrm{op}}^{1/2}.$$
   - At $m = 2$, $\alpha_2^*(B) = \|B\|_{\mathrm{op}}$ recovers `thm:floor` identically. Because $\Pi_{\mathrm{Sym}^{m+1}} \le \Pi_{\mathrm{Sym}^m} \otimes I$, the hierarchy is monotonically non-increasing ($\|B\|_{\mathrm{op}} = \alpha_2^*(B) \ge \alpha_3^*(B) \ge \cdots \ge \|B\|_{\mathrm{inj}}$) and converges to $\|B\|_{\mathrm{inj}}$ by quantum de Finetti. By contrast, a purely linear (no-trace) $m$-copy map for $m \ge 3$ cannot match a degree-2 output on $\psi^{\otimes m}$ by homogeneity, proving partial trace of the $m - 2$ spectator copies is both necessary and sufficient.

2. **Exact Closed-Form Hierarchy on the 2-Mode Prototype (Theorems 1–2):**
   For $B(\frac{|01\rangle + |10\rangle}{\sqrt{2}}) = |0\rangle$ ($\|B\|_{\mathrm{op}}^2 = 1$, $\|B\|_{\mathrm{inj}}^2 = 1/2$), the exact Dicke-state eigenvalues are $\frac{2k(m-k)}{m(m-1)}$, giving
   $$\alpha_{2r-1}^*(B)^2 = \alpha_{2r}^*(B)^2 = \frac{r}{2r - 1} = \frac{1}{2} + \frac{1}{2(2r - 1)} \downarrow \frac{1}{2} = \|B\|_{\mathrm{inj}}^2,$$
   strictly breaking $\|B\|_{\mathrm{op}}^2 = 1$ already at $m = 3$ copies ($2/3 < 1$).

3. **Exact 3-Copy Breakthrough on 1D Inviscid Burgers $B_0$ on $\mathbb{Z}_4$ (Theorems 3–5):**
   On Pandita et al.'s own 1D inviscid Burgers collision map $B_0$ on $\mathbb{Z}_4$ ($M = 4$: $\|B_0\|_{\mathrm{op}}^2 = 4$, $\|B_0\|_{\mathrm{inj}}^2 = 3/2$), all four momentum sectors of $\Pi_{\mathrm{Sym}^3}(B_0^\dagger B_0 \otimes I)\Pi_{\mathrm{Sym}^3}$ share the exact characteristic polynomial $\lambda^2(\lambda - \frac{1}{3})(\lambda^2 - \frac{8}{3}\lambda + \frac{10}{9})$, giving the exact closed-form 3-copy floor
   $$\alpha_3^*(B_0)^2 = \frac{4 + \sqrt{6}}{3} \approx 2.14983 < \frac{9}{4} < 4 = \|B_0\|_{\mathrm{op}}^2.$$
   Adding just **one** spectator copy ($m = 3$) removes **$> 74\%$** of the entire entangled-input tax ($4 - 1.5 = 2.5 \to 2.1498 - 1.5 = 0.6498$) and boosts acceptance probability by **$1.86\times$** ($46.5\%$ vs $25.0\%$), certified in the Lean 4 kernel via exact integer Sylvester leading principal minors of $9G - 4M_{\mathrm{raw}} \succ 0$.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_dyson_carleman_mcopy_cptp.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `DysonCarlemanMCopyCPTP.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` ZERO-AXIOM kernel certificates).
