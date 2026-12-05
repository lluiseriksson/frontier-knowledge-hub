# Acyclic Complexes & Gorenstein Dimensions over Hierarchical Groups `bar{F}` (arXiv:2609.36823)

- **Authors:** Ioannis Emmanouil, Olympia Talelli
- **Core Results:**
  - **Contractibility Equivalence over `bar{F}` (`Main Theorem`):** For any commutative ring `k` and group `G` in the Kropholler-Talelli hierarchical closure `bar{F}` (generated from finite groups by `LH` and `Phi`), every acyclic complex of projective `kG`-modules is contractible iff the order of every finite subgroup of `G` is invertible in `k` and every acyclic complex of projective `k`-modules is contractible.
  - **Corollaries for `QG`, Torsion-Free `ZG` & Gorenstein Dimensions:** Proves contractibility (and pure acyclicity of flat acyclic complexes) unconditionally over `QG` for any `bar{F}`-group and over `ZG` for torsion-free `bar{F}`-groups, equating Gorenstein and ordinary homological dimensions (`Gpd = pd`).
- **Verification:** `verify_hierarchical_groups_acyclic_complexes.py` + `HierarchicalGroupsAcyclicComplexes.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
