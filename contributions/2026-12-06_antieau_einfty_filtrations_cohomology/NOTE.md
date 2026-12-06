# Filtrations and Cohomology III: Cohomology of $\mathbf{E}_\infty$-Rings (Antieau, `arXiv:2512.15509`)

- **Cycle:** `952`
- **Date:** `2026-12-06`
- **Paper:** *Filtrations and cohomology III: cohomology of $\mathbf{E}_\infty$-rings* (`eooinf.tex`)
- **Author:** Benjamin Antieau
- **ArXiv:** `2512.15509` (`math.AT`, `math.KT`)
- **Primary Lemma:** `antieau_einfty_filtrations_cohomology`
- **Verification:** `OVH Python (verify_antieau_einfty_filtrations_cohomology.py, -W error) + Lean 4.36.0 (AntieauEinftyFiltrationsCohomology.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Definitions & Theorems
1. **Hodge Filtration on $\mathbf{E}_\infty$-Infinitesimal Cohomology (`lem:graded`, `lem:intro_poincare`):**
   For a map of $\mathbf{E}_\infty$-rings $k \to R$, the derived infinitesimal cohomology $\mathcal{F}^\star_H \mathrm{Inf}^{\mathbf{E}_\infty}_{R/k}$ satisfies $\mathrm{gr}^i_H \mathrm{Inf}^{\mathbf{E}_\infty}_{R/k} \simeq \mathrm{Sym}^i_R(\mathbb{L}^{\mathbf{E}_\infty}_{R/k}[-1])$, with Poincaré Lemma $\mathrm{Inf}^{\mathbf{E}_\infty}_{R/k} \simeq k$ in rational/zero-characteristic settings and $\widehat{\mathrm{Inf}}^{\mathbf{E}_\infty}_{R/k} \simeq k^\wedge_R$ under $0$-surjective connective hypotheses (`prop:1connective`).
2. **$\mathbf{E}_\infty$-Quillen and HKR Filtrations (Sections 2–4, `prop:hkr`):**
   - Applying the Hodge filtration to $R \to R \otimes_k R$ gives the $\mathbf{E}_\infty$-Quillen spectral sequence $E^1_{s,t} = \pi_{s+t}(\mathrm{Sym}^{-s}_R(\mathbb{L}^{\mathbf{E}_\infty}_{R/k})) \Rightarrow \pi_{s+t}(R \otimes_k R)$.
   - Applying the Hodge filtration to $R \to \mathrm{THH}(R/k)$ gives the complete $\mathbf{E}_\infty$-HKR filtration $\mathcal{F}^\star_{\mathrm{HKR}}\mathrm{THH}(R/k) = \mathcal{F}^\star_H \mathrm{Inf}_{R/\mathrm{THH}(R/k)}$ with $\mathrm{gr}^i_{\mathrm{HKR}}\mathrm{THH}(R/k) \simeq \mathrm{Sym}^i_R(\mathbb{L}^{\mathbf{E}_\infty}_{R/k}[1])$.
3. **Décalage & Adams Spectral Sequence Bridge:**
   For $k = \mathbb{S}$ and $R = \mathbb{F}_p$, $\mathcal{F}^\star_H \widehat{\mathrm{Inf}}^{\mathbf{E}_\infty}_{\mathbb{F}_p/\mathbb{S}}$ converges to $\mathbb{S}^\wedge_p$ and receives a filtered map from the $\mathbf{E}_1$ Adams $E_1$-page while mapping to the $\mathrm{Dec}$ $E_2$-page $\mathrm{Tot}(\tau_{\ge \star}\mathbb{F}_p^\bullet)$.
