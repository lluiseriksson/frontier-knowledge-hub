# Benjamin Antieau (arXiv:2511.14731) — Filtrations and Cohomology II: The Gauss–Manin Connection

- **Source:** [arXiv:2511.14731](https://arxiv.org/abs/2511.14731) (`gm.tex`)
- **Author:** Benjamin Antieau (Northwestern University)
- **Domain:** Derived Algebraic Geometry, Hochschild Homology & Mixed Characteristic Cohomology

## Core Results

1. **Derived Gauss–Manin Connection Across Three Cohomology Theories (`thm:main`):**
   Given maps of derived commutative rings $k \to R \to S$, Antieau constructs complete multiplicative Gauss–Manin filtrations $\mathcal{F}^\star_{\mathrm{GM}}$ generalizing Katz–Oda and yielding coherent cochain complexes with Griffiths transversality:
   - **HKR-filtered Hochschild Homology:** $\mathrm{gr}^i_{\mathrm{GM}} \mathrm{HH}_{\mathrm{fil}}(S/k) \simeq \mathrm{HH}_{\mathrm{fil}}(S/R) \otimes_R \mathrm{ins}^i \Lambda^i \mathbb{L}_{R/k}[i]$ (when $k, R, S$ are connective).
   - **Hodge-filtered Infinitesimal Cohomology:** $\mathrm{gr}^i_{\mathrm{GM}} \mathcal{F}^\star_H \widehat{\mathrm{Inf}}_{S/k} \simeq \mathcal{F}^\star_H \widehat{\mathrm{Inf}}_{S/R} \widehat{\otimes}_R \mathrm{ins}^i \mathrm{LSym}^i(\mathbb{L}_{R/k}[-1])$.
   - **Hodge-filtered Derived de Rham Cohomology:** $\mathrm{gr}^i_{\mathrm{GM}} \mathcal{F}^\star_H \widehat{\mathrm{dR}}_{S/k} \simeq \mathcal{F}^{\star-i}_H \widehat{\mathrm{dR}}_{S/R} \widehat{\otimes}_R \mathbb{L}_{R/k} \to \cdots$ recovering classical Griffiths transversality and Katz–Oda in the smooth case.
2. **Strong Nilinvariance in Infinitesimal Cohomology (`thm:nilinvariance`):**
   If $R \to S$ is a canonical cover with $\pi_0 R \twoheadrightarrow \pi_0 S$, then $\widehat{\mathrm{Inf}}_{R/k} \xrightarrow{\sim} \widehat{\mathrm{Inf}}_{S/k}$ (extending characteristic-$0$ Kashiwara's Lemma / derived de Rham nilinvariance to mixed characteristic without Bhatt-style $\mathrm{char}=0$ restrictions, and recovering Hartshorne algebraic de Rham comparison as the Gauss–Manin connection).

## Verification Summary

- `verify_antieau_derived_gauss_manin_connection.py`: Exact integer/rational (`Fraction`) checks on the Katz–Oda filtration of $\Omega^\bullet_{S/k}$ for $R = \mathbb{Q}[x_1, \dots, x_r]$, $S = R[y_1, \dots, y_s]$: verifies exact binomial Vandermonde split $\binom{r+s}{i} = \sum_{n=0}^i \binom{r}{n}\binom{s}{i-n}$ for associated graded pieces $\Omega^{i-n}_{S/R} \otimes_R \Omega^n_{R/k}$, explicit Griffiths transversality shift $\nabla(\mathcal{F}^n) \subseteq \mathcal{F}^{n-1} \otimes \Omega^1$ and flatness $\nabla^2 = 0$ on explicit differential $1$- and $2$-forms in $\Omega^\bullet_{\mathbb{Q}[x_1,x_2,y_1,y_2]/\mathbb{Q}}$, and mixed-characteristic Enriques surface $\mathbb{Z}_2$-de Rham Betti decomposition $10 + 1$.
- `AntieauDerivedGaussManinConnection.lean`: 20 Lean 4.36.0 theorems formalizing Katz–Oda filtration degree shifts, Griffiths transversality weight shifts $(\star - i) + i = \star$, Hodge/GM bigraded shifts, and Koszul-exterior symmetry identities (zero bad axioms, zero `omega`).
