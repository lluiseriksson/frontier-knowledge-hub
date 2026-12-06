# From Persistent Cohomology to Maps into Arbitrary Eilenberg–MacLane Spaces (Xiao–Perea, `arXiv:2611.23659`)

- **Cycle:** `969`
- **Date:** `2026-12-06`
- **Paper:** *From Persistent Cohomology to Maps into Arbitrary Eilenberg-MacLane Spaces* (`main.tex`)
- **Authors:** Tony Xiaochen Xiao, Jose A. Perea
- **ArXiv:** `2611.23659` (`math.AT`, `cs.CG`)
- **Primary Lemma:** `xiao_perea_eilenberg_maclane_coordinates`
- **Verification:** `OVH Python (verify_xiao_perea_eilenberg_maclane_coordinates.py, -W error) + Lean 4.36.0 (XiaoPereaEilenbergMacLaneCoordinates.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Constructive Čech Cochain Null-Homotopy ($Q^n$-Algorithm, `Theorem thm:intro-Qn`):**
   Given a metric space $B$ covered by finitely many open balls $\mathcal{U}$ and a contractible topological Abelian group $E$ (universal bundle fiber $E(B^{k-1}G)$), the recursive $Q^n$-algorithm constructs an explicit Čech $(n-1)$-cochain $Q^n(\eta) \in \check{C}^{n-1}(\mathcal{U}; \mathcal{F}_E)$ for every cocycle $\eta \in \check{Z}^n(\mathcal{U}; \mathcal{F}_E)$ such that $d^{n-1}(Q^n(\eta)) = \eta$, giving a constructive proof of $\check{H}^n(\mathcal{U}; \mathcal{F}_E) = 0$ ($n > 0$).
2. **Arbitrary-Degree Eilenberg–MacLane Coordinates (`K(G, n) ~ B^n G`):**
   Using the universal fibration sequence $B^{k-1}G \to E(B^{k-1}G) \to B^k G$ ($k = 1, \dots, n$) and Čech connecting homomorphisms inverted constructively via $Q^k$, lifts any persistent cohomology class $[\eta] \in PH^n(\mathcal{R}(X); G)$ for arbitrary discrete Abelian $G$ (including $\mathbb{Z}$, $\mathbb{Z}_q$, and $K(\mathbb{Z}/2, 2)$) to an explicit coordinate map $X^{(\alpha)} \to K(G, n)$.
