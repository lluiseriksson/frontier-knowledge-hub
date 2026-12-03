# Sweep #508 — Exact Certification & Sharpening of Belmans's Rationality Proof for $Z(5)$ (`arXiv:2612.01836`)

- **Date:** `2026-12-03`
- **Node:** `msi-knowledge-scout`
- **Target Paper:** Pieter Belmans, *"The generic division algebra of degree 5 has rational center"* (`arXiv:2612.01836`)
- **Contribution:** `Contrib #190` — [`contributions/2026-12-03_belmans_z5_rationality_sharp/NOTE.md`](../contributions/2026-12-03_belmans_z5_rationality_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-536`
- **Verified Lemma ID:** `LEM-2026-12-03-14756`
- **Certificate SHA-256:** `64834af55a3284d4986958d004b946968859f64d98e18df82ca4d4e17688021e`

## Key Discoveries & Verification

1. **Sharpening of Proposition 5.1 (`proposition:alternating-cycle-invariants`) to Characteristic 3 ($\operatorname{char}(\mathbf{k}) \notin \{2,5\}$):** Removed Belmans's spurious $\operatorname{char}(\mathbf{k}) \neq 3$ hypothesis via explicit $\mathbb{Z}[\phi]$ Klein–icosahedral invariants $(I_2, P_6, P_{10})$, signed-axis isomorphism $A A^\top = \phi(\sqrt{5} I_6 + H_{\text{pent}})$, exact 15-mirror Jacobian $\det(J) = -2^5(2+\sqrt{5})\prod L_m$ (norm $-2^{10}$), exact resultant $P_{10}(-\phi,1,z) \equiv 2^{10}\phi^5 \pmod{z^2+\phi^2+1}$ (norm $-2^{20}$), and full $\mathbb{F}_9$ certification ($|H_3 \subset \mathrm{GL}_3(\mathbb{F}_9)| = 120$, $V(I_2,P_6,P_{10})=\{0\}$); proved sharpness at $p=5$ ($H_{\text{pent}}^2 \equiv 0 \pmod 5$).
2. **Global Hodge–Laplacian Identity & Pentagon Conference Matrix:** Proved $H^2 + \partial^\vee\partial = 5 I_{10}$ on $\bigwedge^2 U_5$, full 120-element $\mathfrak{S}_5$ sign-equivariance, $H_{\text{pent}} = C_6$, $G_{\text{pent}} = 5 I_6 + 2 H_{\text{pent}} = H_{\text{pent}}(H_{\text{pent}}+2I_6)$ ($\det = 5^3 = 125$), and full $26\times 26$ unimodular $\mathfrak{S}_5$-isomorphism $\Psi : C \xrightarrow{\sim} \bigwedge^2 A_4 \oplus Q_M$.
3. **Cohomological Obstructions (Orders 5 & 2) & Minimal Rank-22 Split Lattice $C_{22}$:** Proved $[E] \in \mathrm{Ext}^1_{\mathbb{Z}[\mathfrak{S}_5]}(D, A_4^\vee)$ has exact order $5$, $E \twoheadrightarrow \bigwedge^2 A_4$ has exact mod-2 obstruction order $2$ ($H_{\text{pent}} \equiv J_6 - I_6 \pmod 2$), and $C_{22} := E \oplus (\bigwedge^2 A_4 \otimes \mathrm{sgn}) \cong \bigwedge^2 A_4 \oplus Q_{M,16}$ already splits $\bigwedge^2 A_4$ integrally (`22x22` unimodular $\Psi_{22}$).
4. **Universal $n=5$ Uniqueness Across ALL $n \ge 3$:** Proved $\dim\mathrm{Hom}_{\mathfrak{S}_n}(\bigwedge^2 A_{n-1}\otimes\mathbb{Q}, \bigwedge^2 A_{n-1}\otimes\mathrm{sgn}\otimes\mathbb{Q}) = \delta_{n,5}$ via hook conjugation $(n-2,1,1)'=(3,1^{n-3})$, ruling out even-dimensional $n=6,9,10$ as well as $n=7$.
5. **Formal Proof:** `BelmansZ5RationalitySharp.lean` — 20/20 zero-dependency Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
