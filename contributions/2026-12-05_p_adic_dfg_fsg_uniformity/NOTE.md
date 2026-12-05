# p-adic Definably Amenable Radicals & Uniform dfg-fsg Decompositions (`arXiv:2611.29554`)

- **Paper:** Zhentao Zhang, *On the uniformity of definably amenable radicals and dfg-fsg decompositions in $p$-adically closed fields* (`arXiv:2611.29554`).
- **Core Mechanisms:**
  1. **Finite Atlas Cover & Uniform Formula ($\delta_D$):** For a fixed definable family $G_{M,a} \le \mathrm{GL}_n(M)$ across all primes $p$ and models $M = M_p \models p\mathrm{CF}$, compactness yields finitely many Lie atlas templates $\mathcal{T}_1,\dots,\mathcal{T}_s$ covering all admissible parameters $a$:
     $$\delta_D(x;w) := \gamma(x;w) \wedge \bigvee_{i=1}^s \exists v_i \bigl(\mathrm{Cert}_{\mathcal T_i}(w,v_i) \wedge P_{\mathcal T_i}(x;w,v_i)\bigr).$$
  2. **Radical Reduction via Bounded Conjugacy:** Given an atlas witness $(a,b)$ with $\mathfrak r_{a,b} = \mathrm{rad}(\mathfrak g_{a,b})$ and semisimple quotient $\mathfrak s_{a,b} = \mathfrak g_{a,b}/\mathfrak r_{a,b}$, the adjoint map $\alpha_{a,b}: G_{M,a} \to \mathrm{Aut}(\mathfrak s_{a,b})(M)$ pulls back bounded conjugacy to the definably amenable radical:
     $$D(G_{M,a}) = \alpha_{a,b}^{-1}\bigl(\mathrm{BC}(\alpha_{a,b}(G_{M,a}))\bigr).$$
  3. **Fixed-Dimension Solvable Bound:** Because $\dim \mathfrak g \le d$, solvability of an ideal $\mathfrak i \le \mathfrak g$ is equivalent to vanishing of the $d$-th derived subalgebra $\mathfrak i^{(d)} = 0$, making $\mathrm{rad}(\mathfrak g_t)$ uniformly first-order definable without quantification over unbounded lengths.
  4. **Exact Decomposition Sequence & Ambient $\mathrm{GL}_n$ Padding:** Setting $\mathfrak c_{a,b} = \mathrm{ad}^{-1}(\mathrm{Lie}(\mathrm{BC}(A_{a,b})))$ and $\mathfrak q_{a,b} = \mathfrak s_{a,b}/\mathfrak c_{a,b}$ with $\dim \mathfrak q_{a,b} \le n$ gives a uniformly definable homomorphism $\pi_{a,b}: G_{M,a} \to \mathrm{GL}_n(M)$ (by identity-block padding) with $\ker \pi_{a,b} = D(G_{M,a})$ and quotient $S_{M,a,b}$ having trivial definably amenable radical.
  5. **Valuation Tangent & $\Gamma$-Exhaustions:** Both $\mathrm{Lie}(G)$ via infinitesimal balls $\mathfrak m(t/\epsilon) \wedge \mathfrak m((h - I - tX)_{ij}/(\epsilon t))$ and symmetric nested $\Gamma$-exhaustions $E_\lambda = E_\lambda^{-1} \subseteq E_{\lambda'}$ ($\lambda \le \lambda'$) are definable uniformly across all primes $p$.
- **Artifacts:**
  - Exact integer/rational verifier: `verify_p_adic_dfg_fsg_uniformity.py`
  - Zero-axiom Lean 4 formalization: `PAdicDfgFsgUniformity.lean`
