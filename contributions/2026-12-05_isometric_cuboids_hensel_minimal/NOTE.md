# Definably Isometric Cuboids Over Hensel Minimal Fields (arXiv:2611.06413)

- **Paper:** *Definably isometric cuboids over Hensel minimal fields* (Marcelo Fortmann, HHU Düsseldorf)
- **Source inspected:** `main.tex` (`1-112`), `section_1.tex` (`1-74`), `section_2.tex` (`1-87`), `section_3.tex` (`1-332`) — full content
- **Domain:** Model theory of valued fields, $1$-h-minimality, ultrametric geometry

## Core Mathematical & Algorithmic Takeaways

1. **Rigidity of Definable Cuboid Isometries (`Theorem theo:1.1` / `theo:infinite_residue_field_isometric_cuboids_equal_up_to`):**
   - Over any non-trivially valued field $K$ whose theory $\mathrm{Th}(K)$ is $1$-h-minimal (both finite and infinite residue field, arbitrary residue characteristic), two cuboids $P, P' \subset K^n$ (Cartesian products of balls) are definably isometric iff they are equal up to translation and coordinate permutation.
   - This rules out definable lifts of cardinality bijections $k \to k^2$ (e.g., $\mathcal{O} \times \mathcal{M}$ cannot be definably isometric to $\mathcal{O} \times \mathcal{O}$ when residue field $k$ is infinite).
2. **Relative Cuboid Dimension & Strict Nesting Invariance (`Section 2`, `Lemma lemm:dim-type_intersection_with_ball`):**
   - For cuboids $P, Q \subset K^n$ around $0$, the relative dimension type $t(P/Q) \in \{0,1\}^n$ sets $t_i = 0 \iff \pi_i(P) \subseteq \pi_i(Q)$ and $\dim(P/Q) = \sum_{i=1}^n t_i$.
   - Over $\mathcal{M} \times \mathcal{M}$, $\dim(\mathcal{O} \times \mathcal{M} / \mathcal{M}^2) = 1 \neq 2 = \dim(\mathcal{O}^2 / \mathcal{M}^2)$.
   - Moreover, $t(P / Q \cap P) = t(P/Q)$, and for strictly nested balls $B \subsetneq B'$ around $0$, $t(P \cap B' / B) = t(P/B)$.
3. **Voxelization Counting via $1$-Lipschitz Cell Decomposition (`Proposition prop:counting_balls`, `Theorem theo:1-Lipschitz_cell_decomposition`):**
   - Under $1$-h-minimality, every definable $X \subseteq K^n$ partitions into $N$ cells whose coordinate-permuted graphs are $1$-Lipschitz, descending to bijections $\mathrm{vox}_{B^n}(\mathrm{graph}(f)) \to \mathrm{vox}_{B^d}(\mathrm{dom}(f))$ (`Remark rema:1-Lipschitz_map_induces_bijection`).
   - Consequently, $\#(\mathrm{vox}_{B^n}(X) \cap \mathrm{vox}_{B^n}(A^n)) \le N \cdot (\#\mathrm{vox}_B(A))^{\dim(X)}$, separating $m^{\dim(P'/B)}$ from $N \cdot m^{\dim(P/B)}$ (`n - i` vs `n - (i - 1)`) for large $m$.
4. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float integer models of sorted cuboid valuation profiles, Hamming-sum relative dimension $\dim(P/Q) \in [0..n]$, strict nested intersection invariance, ultrametric $1$-Lipschitz sup-norm equality, and polynomial separation $N \cdot m^d < m^{d+1}$.
