# Cycle #405 — arXiv:2612.04754: Topological 5d $\mathcal{N}=2$ Gauge Theory with Surface Operators

- **Paper:** *Topological 5d $\mathcal{N}=2$ Gauge Theory with Surface Operators: From a Surface Unknot Detector, to ECH = HM = HF, and $A_\infty$-$n$-categories of Knots and Branes* (Arif Er, Meng-Chwan Tan, `arXiv:2612.04754`, `hep-th` / `math.AG`)
- **Total Verified Theorems:** `7,060` (`7,040 -> 7,060`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_topological_5d_gauge_surface_ops.py` (`python -W error`, zero-float `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_topological_5d_gauge_surface_ops.json` (`CERT_SHA256=670114673e444647f6d24575b663ae59230db36eb836bf8228637ee09deca4e7`)
  - Lean 4.36.0 Proof: `Topological5dGaugeSurfaceOps.lean` (20 theorems in `namespace Topological5dGaugeSurfaceOps`)

## Summary of Formal & Computational Verification & Audit

1. **SU(2) Meridian Holonomy & Large-Gauge Missing-$i$ Audit (`Eqs. 1236–1240, 1312–1369`):**
   - **Audit Finding:** Lines 1237–1240 write the meridian monodromy as $\rho(m_K) = \operatorname{diag}(e^{2\pi\alpha}, e^{-2\pi\alpha})$ (and large gauge transformation $g = \operatorname{diag}(e^{m\theta + n\psi}, e^{-(m\theta + n\psi)})$ at line 1312), omitting the imaginary unit $i$. Using rational Taylor lower bounds at $\alpha = 1/4$ (`pi/2 > 3/2`), $\operatorname{Tr}\rho(m_K)$ without $i$ exceeds $299/64 > 9/2$ (`> 4`) and is non-unitary ($SL(2,\mathbb{R})$ rather than $SU(2)$), directly contradicting line 1369 (*"a traceless $SU(2)$ matrix"*). With the unitary phase $e^{\pm 2\pi i\alpha}$, $\alpha = 1/4$ yields $\operatorname{diag}(i,-i)$ (`Tr = 0, det = 1`).
   - Verified large-gauge quantization $w + 4\alpha n \in \mathbb{Z}$ for $0 < \alpha < 1$ restricts to $\alpha \in \{1/4, 1/2, 3/4\}$, with tracelessness selecting $\{1/4, 3/4\}$.
2. **Ramified Instanton Virtual Dimension & ECH Index Gluing (`Eqs. 1453–1600`):**
   - Verified on $(S^4, S^2)$ ($\chi=2, \sigma=0$) that $I_{k'} = 8k' - 3 \equiv 5 \pmod 8 \neq 0$ for all $k'\in\mathbb{Z}$, forcing non-isolated critical manifolds.
   - Verified closed $M_3\times S^1$ ($\chi=\sigma=0, \alpha=1$) collapse $I_\Sigma = -2l + \Sigma\cap\Sigma = -c_1(K)[\Sigma] + \Sigma\cap\Sigma$, Conley--Zehnder parity mod 2 invariance, and open-cylinder index gluing additivity.
3. **$\varsigma$-Deformed 3d Hitchin Orthogonal Involution (`Eq. 613–623`):**
   - Verified $R_\varsigma^2 = I_2$ for $R_\varsigma = \begin{pmatrix} \sin\varsigma & \cos\varsigma \\ \cos\varsigma & -\sin\varsigma \end{pmatrix}$ across rational Pythagorean angles and exact inverse recovery of the $\varsigma=0$ ramified Hitchin equations.
