# An Abstract Index Theorem via Rees Algebras (arXiv:2608.30587)

- **Author:** Eugenio Landi (Sapienza Università di Roma)
- **Core Results:**
  - **Smooth Rees Modules for Filtered DGAs (`Section sec:filtered-complexes`):** Introduces the smooth Rees construction `C^omega_R A` alongside classical `R A = bigoplus_a t^a F^a A`, supporting germs of smooth `A`-valued functions on `R_{>0}` with filtration-compatible Laurent expansions together with pointwise and coefficient-wise traces.
  - **Abstract Index Theorem (`Theorem/Corollary thm.index`, `thm.index-beta`):** Given compatible FDGAs with traces `A -> B`, an action `G x A -> A`, and an odd element `beta(t)` with curvature `f_0 + f_1 = d_B beta + beta^2` having constant trace (`Proposition prop:constant-trace-criterion`), proves `tr_B(e^{f_0 + f_1}) = tr_{gr^ A}(e^{gamma} h)` cleanly via Dyson simplex expansions.
  - **Geometric Specialization:** Recovers Getzler rescaling and the Ludewig-Yi localization formula for loop space Chern characters directly from the Clifford-order filtration on integral kernels.
- **Verification:** `verify_abstract_index_rees_fdga.py` + `AbstractIndexReesFdga.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).