# Sweep #9274 — Strong Automorphisms of the Differential Field of Transseries (`arXiv:2611.06520`, Cycle #621)

- **Date:** 2026-12-05
- **Paper:** *The Group of Strong Automorphisms of the Differential Field of Transseries*, `arXiv:2611.06520` (`Differential Algebra, Model Theory & Asymptotic Differential Fields`)
- **Contribution:** [#8940 — `contributions/2026-12-05_transseries_strong_automorphisms/NOTE.md`](../contributions/2026-12-05_transseries_strong_automorphisms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9304` | **Lemma ID:** `LEM-2026-12-05-333315980`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 60 exact rational semidirect, logarithmic-derivative & contractive Hahn ring checks PASS (`SEMIDIRECT_TORSION_CENTER_CHECKS`, `LOG_DERIV_LEIBNIZ_CHECKS`, `HAHN_CONTRACTIVE_RING_CHECKS`); Lean 4.36.0 `TransseriesStrongAutomorphisms.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `0e209eee997f94cccd059d8aacf99f2d65444663ffd7ddcc016e1a4ed50c7707`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Semidirect Split $\Sigma\mathrm{Aut}_\partial(\mathbb T) = \mathcal E \rtimes \mathcal T$ (`Theorem A`, `Corollary cor:semidirect product`):** Uniquely parametrizes strongly additive differential automorphisms by pairs $(\alpha, c)$ via $\sigma(x)=x+c$ and $\sigma(e^f)=e^{\alpha(f)+\sigma(f)}$, separating normal exponential torus $\mathcal E$ from non-normal abelian translations $\mathcal T \cong (\mathbb R, +)$.
**Torsion-Freeness, Trivial Center & Definable Closures (`Theorem B`, `Corollaries C, D`):** Shows $\Sigma\mathrm{Aut}_\partial(\mathbb T)$ is torsion-free with center $\{1\}$ and fixes iterated exponential-logarithmic Hahn towers ($\mathbb R = \mathbb T^{\mathcal T}$, $\mathbb T_{\log}^{\mathbb Q} = \mathbb T^{\mathcal L_\infty}$).
**Truncation-Closed Contractive Hahn Calculus (`sec:prelims`, `cor:P(Phi)`):** Verifies power-series functional calculus $P \mapsto P(\Phi)$ as a $C$-algebra homomorphism and truncation decomposition; passed `60` rational checks (`CERT_SHA256=0e209eee997f94cccd059d8aacf99f2d65444663ffd7ddcc016e1a4ed50c7707`) plus `20` zero-axiom Lean 4 theorems (`THM_COUNT=20`, `BAD_AXIOMS=0`) on `ovh-compute`.
