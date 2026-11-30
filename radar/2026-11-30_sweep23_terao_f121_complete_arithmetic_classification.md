# Radar Sweep #23 — Complete All-Field Arithmetic Classification & Symbolic $\mathbb{Z}[\psi]$-Saito Proof of Tsujie's $\mathbb{F}_{121}$ Counterexample to Terao's Conjecture (`arXiv:2611.35004v1`)

- **Date:** 2026-11-30
- **Source:** Shuhei Tsujie, *A counterexample to Terao's conjecture for free hyperplane arrangements over $\mathbb{F}_{121}$* (`arXiv:2611.35004v1`, Nov 2026).
- **Contribution Built:** Contribution #29 (`contributions/2026-11-30_terao-f121-complete-arithmetic-classification/`), `OPP-2026-11-30-37`.

## Key Findings
1. **SageMath-Free 325-Monomial Symbolic $\mathbb{Z}[\psi]$-Saito Basis & All-Prime Freeness:** Constructed explicit primitive $\mathbb{Z}[\psi]$-derivations $(\theta_E, \theta_1^{\mathrm{clean}}, \theta_2^{\mathrm{clean}})$ satisfying $\det[\theta_E, \theta_1^{\mathrm{clean}}, \theta_2^{\mathrm{clean}}] \equiv 6(2\psi+1)^2 Q(\mathcal{A})$ identically across all 325 degree-24 monomials in $\mathbb{Z}[\psi][x,y,z]$. Since $N(6(2\psi+1)^2) = 2^3 \cdot 3^3 \cdot 11^2$ (only $\mathfrak{p}_1^2$ above $p \ge 5$) and all 2,637 nonzero $3\times 3$ hyperplane minors have norms $\pm 2^a 3^b$, $\mathcal{A}_{\mathfrak{p}}$ has good reduction and is **free $(1, 13, 13)$ for EVERY prime ideal $\mathfrak{p}$ above EVERY prime $p \ge 5$ EXCEPT $\mathfrak{p}_1 = (11, \psi - 5)$**.
2. **Realization-Space Uniqueness & Complete All-Field Classification (Zero-Axiom Lean 4.36.0):** Proved $\alpha^2(\beta^2 + \beta - \alpha - 1) = (\alpha - 1)(\alpha^3 - \alpha^2 - 1)$ over any commutative ring, forcing $\alpha^3 - \alpha^2 - 1 = 0$ uniquely from 12 lines (and all 27 lines from 5 seeds), plus exact char-2 (`-2α`) and char-3 (`-3α^2`) unrealizability witnesses. Classifies Terao's conjecture for $M(\mathcal{A})$ over **every** field $\mathbb{K}$: fails iff $\operatorname{char}(\mathbb{K}) = 11$ and $\mathbb{F}_{121} \subseteq \mathbb{K}$ (unique minimal field $\mathbb{F}_{121}$, extends to $\overline{\mathbb{F}}_{11}$ and all ranks $\ell \ge 3$).
3. **Exact $\mathbb{F}_{11}$ Plus-One Generated (POG) Resolution & Deletion-Minimality:** Proved $D_0(\mathcal{A}_{\mathfrak{p}_1})$ is POG with exact resolution $0 \to S(-19) \to S(-11)\oplus S(-17)^2 \to D_0(\mathcal{A}_{\mathfrak{p}_1}) \to 0$ (Chern $11^2+17^2+17^2-19^2 = 338 = 13^2+13^2$, Hilbert `d=10..20` exact), and proved all 27 restriction sizes satisfy $|\mathcal{A}^H| \in \{10, 11, 12\} < 14$ (**deletion-minimal**, zero free 1-deletions).

## Verification Status
- **Lean 4.36.0 (`TeraoF121Classification.lean`):** `EXIT 0`, `-DwarningAsError=true`, 9/9 theorems (6 zero-axiom), `0 sorry`, `0 warnings`, `0 Classical.choice`.
- **Python (`verify_terao_f121_classification.py`):** `python -W error`, AST-audited `0` floats/`0` `ast.Div`, `OVERALL: ALL PASS`.
