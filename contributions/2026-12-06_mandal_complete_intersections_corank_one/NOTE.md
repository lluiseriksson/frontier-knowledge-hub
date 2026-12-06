# Methods in Complete Intersections in Corank One (Mandal, `arXiv:2512.02373`)

- **Cycle:** `977`
- **Date:** `2026-12-06`
- **Paper:** *Methods in complete intersections in corank one* (`15Aug26ManojAddCoRank1.tex`)
- **Author:** Satya Mandal
- **ArXiv:** `2512.02373` (`math.AC`, `math.KT`)
- **Primary Lemma:** `mandal_complete_intersections_corank_one`
- **Verification:** `OVH Python (verify_mandal_complete_intersections_corank_one.py, -W error) + Lean 4.36.0 (MandalCompleteIntersectionsCorankOne.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Corank-One Projective Splitting Background (`Theorem ABH26Thm3`, `Murthy Thm 3.7`):**
   Contrasts Murthy's corank-zero theorem ($P \cong Q \oplus A \iff c^d(P) = 0 \in F^d K_0(A)$ for $\mathrm{rank}\,P = d = \dim\,A$) with Asok–Bachmann–Hopkins' corank-one splitting ($P \cong Q \oplus A \iff C^{d-1}(P) = 0 \in CH^{d-1}(\mathrm{Spec}\,A)$ for smooth affine $A$ over algebraically closed $\mathrm{char}=0$, $\mathrm{rank}\,P = d - 1$).
2. **Complete Intersections & Splitting Under Quotient Stably-Free Hypothesis (`Hypothesis HypIntro`, Section 1):**
   Assuming stably free modules of rank $d - 2$ over quotient affine algebras $\overline{A} = A/\mathfrak{I}$ ($\dim\,\overline{A} \le d - 1$) are free—which holds unconditionally when $d = 3$ or over $\overline{\mathbb{F}}_p$ ($p \ge d$ via Dhorajia–Keshari)—deduces three corank-one complete-intersection theorems:
   - Moving $Q \twoheadrightarrow IJ$ ($J$ complete intersection of height $d-1$) yields $F \in \mathscr{P}_{d-1}(A)$ with $[Q] = [F] \in K_0(A)$ and $F \twoheadrightarrow I$;
   - Surjection $Q \twoheadrightarrow J = (y_1,\dots,y_{d-1})$ implies $Q \oplus A \cong Q_0 \oplus A^2$;
   - Two-out-of-three property for $I, J, IJ$ to be images of stably free modules in $\mathscr{P}_{d-1}(A)$.
