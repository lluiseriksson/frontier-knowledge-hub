# Cycle #1035 - Noah Porcelli & Ivan Smith (arXiv:2509.21483): Open-Closed Maps and Hopf-Eta Twisting of Spectral Local Systems

- **Source:** arXiv:2509.21483 (*Open-closed maps and spectral local systems*, Noah Porcelli & Ivan Smith).
- **Topic:** Incorporates rank-$1$ spectral local systems $\xi: L \to BGL_1(R)$ into exact spectral Fukaya categories $\mathscr{F}(X; \Psi)$ (associated to commutative tangential pairs $\Psi$ via twisted flow categories) and proves via Schlichtkrull's trace map $BGL_1(R) \subseteq K(R) \to R$ that the open-closed bordism fundamental class $[(L, \xi)] \in R_*(X)$ differs from $[L]$ by a $2$-torsion unit in $R^0(L)^\times$ governed by the stable Hopf map $\eta \in \pi_1^{\mathrm{st}}$.
- **Key Verified Facts:**
  - Exact integer and $\mathbb{F}_2$ verification in the truncated stable homotopy / Hopf-action ring $\mathbb{Z}[\eta]/(2\eta, \eta^4)$ ($\eta^3 = 12\nu \implies 2\eta = 0$), confirming the exact $2$-torsion group property $(1 + \eta x)^2 = 1 + \eta^2 x^2$ and $4$-torsion / $2$-primary concentration ($4\text{-torsion}$ on $2$-step vs $2$-torsion for $\eta^2 = 0$ on orientations).
  - Exact $\mathbb{Z}[\mathbb{Z}/2]$-twisted Morse flow category chain-complex checks verifying $\partial_{\xi}^2 = 0$ on $3$-level moduli posets (`0 -> 1 -> 2`) for arbitrary $\mathbb{Z}/2$-local-system twists!
  - 20 Lean 4 theorems verify $\eta \in \pi_1^{\mathrm{st}}$ prime-$2$ concentration, twisted flow moduli dimension formulas, and Schlichtkrull trace degree offsets in pure constructive `Nat`.
