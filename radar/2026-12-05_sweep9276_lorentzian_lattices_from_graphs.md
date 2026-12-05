# Sweep #9276 — Functorial Real & Complex Lorentzian Lattices from Graphs (`arXiv:2611.35602`, Cycle #623)

- **Date:** 2026-12-05
- **Paper:** *Lorentzian Lattices from Graphs*, `arXiv:2611.35602` (`Lorentzian Lattices, Algebraic Graph Theory & Complex Hyperbolic Groups`)
- **Contribution:** [#8942 — `contributions/2026-12-05_lorentzian_lattices_from_graphs/NOTE.md`](../contributions/2026-12-05_lorentzian_lattices_from_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9306` | **Lemma ID:** `LEM-2026-12-05-333315982`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 3,769 exact integer Kneser Gram-matrix, T(6)-triangle functoriality-failure & PG(2, F_q) symmetric-design checks PASS (`KNESER_LORENTZIAN_GRAM_CHECKS`, `T6_FUNCTORIALITY_FAIL_TRIANGLES`, `PROJECTIVE_PLANE_SYMMETRIC_DESIGN_CHECKS`); Lean 4.36.0 `LorentzianLatticesFromGraphs.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `0833f6676c93be384eae34d0e0169978e9a945cdc3f357ee8047ae462fa0e817`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Functorial $(r, 0, -1)$ Graph-to-Lattice Bridge (`thm:latt-functor`, `ex:affine-fail`):** Quotienting $rI - A$ by its radical maps connected induced subgraphs with $\lambda_2 = r$ functorially into Lorentzian $\mathcal{O}(r)$-lattices whenever $r \neq \lambda_1$ (demonstrated sharp by $K_3 \subset T(6)$ at $r=2=\lambda_1(K_3)$ across $80$ triangles).
**Kneser Family $KG(n,2) \to L_n \subset I_{n,1}$ (`def:kneser-lattices`, `prop:kneser-complement`):** Exhaustively verifies roots $\alpha_{ij} = e_0 + e_i + e_j$ orthogonal to $\gamma = (2 \mid 1^n)^{\mathrm{T}}$ with discriminant $\gamma^2 = n - 4$ and SRG spectrum identities for $5 \le n \le 9$.
**Projective Planes & Complex Hyperbolic Ball Quotients (`def:p2fq`, `maincor:eisen`, `maincor:gauss`):** Verifies $M M^{\mathrm{T}} = qI + J$ across $\mathbb{P}^2_{\mathbb{F}_q}$ ($q \in \{2,3,5,7\}$), modeling $14$-vertex Heawood ($\mathbb{Z}[i]$, $PU(4,1)$) and $26$-vertex bimonster ($\mathbb{Z}[\omega]$, $PU(13,1)$); passed `3,769` Python checks (`CERT_SHA256=0833f6676c93be384eae34d0e0169978e9a945cdc3f357ee8047ae462fa0e817`) and `20` zero-axiom Lean 4 theorems.
