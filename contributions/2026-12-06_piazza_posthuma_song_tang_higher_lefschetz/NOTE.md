# Higher Lefschetz Formulas on $\Gamma$-Proper Manifolds (Piazza–Posthuma–Song–Tang, `arXiv:2512.14318`)

- **Cycle:** `956`
- **Date:** `2026-12-06`
- **Paper:** *Higher Lefschetz formulas on $\Gamma$-proper manifolds* (`Higher-Lefschetz-Version2.tex`, `Introduction-appendix.tex`, `Section1.tex`)
- **Authors:** Paolo Piazza, Hessel B. Posthuma, Yanli Song, Xiang Tang
- **ArXiv:** `2512.14318` (`math.DG`, `math.KT`)
- **Primary Lemma:** `piazza_posthuma_song_tang_higher_lefschetz`
- **Verification:** `OVH Python (verify_piazza_posthuma_song_tang_higher_lefschetz.py, -W error) + Lean 4.36.0 (PiazzaPosthumaSongTangHigherLefschetz.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Homotopy-Commutative Delocalized Characteristic Diagram (`Theorem thm:comm-diagram`):**
   For a discrete group $\Gamma$ acting properly and cocompactly on $M$ and an elliptic-order conjugacy class $\langle\gamma\rangle$ ($M^\gamma \ne \emptyset \implies \gamma$ finite order), Lott's chain map $\tau \colon \mathscr{C}^\bullet_\gamma(\Gamma) \to C^\bullet_\lambda(\mathbb{C}\Gamma, \langle\gamma\rangle)$ and Connes–Moscovici localization $\Phi$ intertwine with the localized/extended Alexander–Spanier complexes $\mathsf{E}^\bullet_{\mathrm{AS}}(M,\gamma)$ and $C^\bullet_{\mathrm{AS},\mathrm{inv}}(M,\gamma)$ up to chain homotopy, yielding
   $\langle \mathrm{Ind}_c(D), \Phi(\tau(c)) \rangle = \langle \mathrm{Ind}_c(D), \rho(\Psi(c)) \rangle$.
2. **Higher Lefschetz Fixed-Point Index Formula (`Theorem intro-main-theorem`):**
   Without polynomial/rapid-decay growth hypotheses on $c \in \mathscr{C}^{2q}_\gamma(\Gamma)$ (avoided via finite-propagation Volterra/heat-kernel estimates), the pairing of the compactly supported index class $\mathrm{Ind}_c(D_V) \in K_0(\mathcal{A}^c_\Gamma(M,E))$ with the delocalized periodic cyclic cocycle $\Phi(\tau(c))$ localizes to $M^\gamma$:
   $$\langle \mathrm{Ind}_c(D_V), \Phi(\tau(c)) \rangle = c(q,n) \int_{M^\gamma} (-i)^{\frac{n-a}{2}} \chi_\gamma \, \Psi^\gamma(c) \wedge AS_\gamma(D_V),$$
   where $c(q,n) = 2(-1)^q \frac{q!}{(2\pi i)^q (2q)!}$, $\chi_\gamma$ is a cutoff function for $Z_\gamma$ on $M^\gamma$, and $AS_\gamma(D_V) = \widehat{A}(M^\gamma) \det^{-1/2}(1 - \gamma|_{N^\gamma} e^{-R^\perp / 2\pi i}) \wedge \mathrm{Tr}(\gamma e^{-F^V/2\pi i})$.
