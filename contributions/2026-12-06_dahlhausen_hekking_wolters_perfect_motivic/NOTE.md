# Cycle #1023 - Dahlhausen-Hekking-Wolters (arXiv:2510.01390): Six-Functor Formalism for Perfect Motivic Homotopy Theory

- **Source:** arXiv:2510.01390 (*Motivic homotopy theory for perfect schemes*, Christian Dahlhausen, Jeroen Hekking & Storm Wolters).
- **Topic:** Constructs unstable $\mathscr{H}^{\mathrm{pf}}(S)$ and stable $\mathrm{SH}^{\mathrm{pf}}(S)$ perfect motivic homotopy categories over perfect schemes in characteristic $p$, proves the six-functor axioms (coefficient system), shows multiplication by $p$ is automatically invertible in $\mathrm{SH}^{\mathrm{pf}}(S)$, and establishes canonical equivalences $\mathrm{SH}(S_0)[1/p] \xrightarrow{\sim} \mathrm{SH}_{\mathrm{idh}}(S_0) \xrightarrow{\sim} \mathrm{SH}^{\mathrm{pf}}(S)$ via the $\mathrm{pcdh}$ and $\mathrm{idh}$ topologies.
- **Key Verified Facts:**
  - Exact finite-field and truncated polynomial perfection checks ($\mathbb{F}_{p^r}$, $\mathbb{F}_p[t]/(t^m)$ for $p \in \{2, 3, 5\}$): Frobenius inverse $x \mapsto x^{p^{r-1}}$ on $\mathbb{F}_{p^r}$ and nilpotent-ideal collapse $(t^{p^k} = 0)$ under perfection colimit modeling universal homeomorphism invariance.
  - Exact `Fraction` / discrete value-group $p$-divisibility $\Gamma[1/p]$ checks verifying localization $\mathbb{Z} \hookrightarrow \mathbb{Z}[1/p]$ and Frobenius degree $p$ cancellation.
  - 20 Lean 4 theorems verify perfection colimit exponents, universal homeomorphism nilpotency steps, and coefficient-system six-functor adjunction bounds in pure constructive `Nat`.
