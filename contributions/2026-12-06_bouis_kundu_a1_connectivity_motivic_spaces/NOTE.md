# $\mathbb{A}^1$-Connectivity of Motivic Spaces (Bouis–Kundu, `arXiv:2512.10712`)

- **Cycle:** `963`
- **Date:** `2026-12-06`
- **Paper:** *$\mathbb{A}^1$-connectivity of motivic spaces* (`final.tex`)
- **Authors:** Tess Bouis, Arnab Kundu
- **ArXiv:** `2512.10712` (`math.AG`, `math.AT`, `math.KT`)
- **Primary Lemma:** `bouis_kundu_a1_connectivity_motivic_spaces`
- **Verification:** `OVH Python (verify_bouis_kundu_a1_connectivity_motivic_spaces.py, -W error) + Lean 4.36.0 (BouisKunduA1ConnectivityMotivicSpaces.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Shifted Unstable $\mathbb{A}^1$-Connectivity over Arbitrary Schemes (`Theorem theoremintrounstable`):**
   For any qcqs base scheme $S$ of valuative dimension $d$ and integer $n \ge 0$, if $E \in \mathcal{P}_{\mathrm{Nis}}(\mathrm{Sm}_S)$ is $n$-connective, then its motivic localization $L_{\mathrm{mot}} E \in \mathrm{H}(S)$ is $(n - d)$-connective as an object of $\mathcal{P}_{\mathrm{Nis}}(\mathrm{Sm}_S)$ (without noetherianity hypotheses).
2. **Perverse Connectivity Preservation (`Definition definitionperverseconnectivity`, `Corollary corollaryLmotpreserveperverseconnectivity`):**
   Calling $E$ *perverse $n$-connective* when $E(X)$ is $(n - d)$-connective for every henselian local essentially smooth $S$-scheme $X$ of valuative dimension $d$, both $L_{\mathrm{Nis}}$ and $\mathrm{Sing}^{\mathbb{A}^1}(E) = |E(- \times \Delta^\bullet)|$ preserve perverse $n$-connectivity (since $\dim_v(X \times \Delta^m) = d + m$ gives $(n - d - m)$-connective $m$-simplices realizing to $(n - d)$-connective $L_{\mathrm{mot}}E$), forcing $L_{\mathrm{mot}} = (L_{\mathrm{Nis}}\mathrm{Sing}^{\mathbb{A}^1})^{\circ \mathbb{N}}$ to preserve perverse $n$-connectivity.
3. **Valuative Open-Complement Bound & Slice Convergence (`Lemma lemmaCMwithvaldim`):**
   For local $(R, \mathfrak{m})$ of valuative dimension $d$ and finitely generated $I \subseteq \mathfrak{m}$, $\dim_v(\mathrm{Spec}(R) \setminus V(I)) \le d - 1$; combined with Gersten injectivity, this implies stable shifted $\mathbb{A}^1$-connectivity and convergence of the slice filtration on homotopy $K$-theory.
