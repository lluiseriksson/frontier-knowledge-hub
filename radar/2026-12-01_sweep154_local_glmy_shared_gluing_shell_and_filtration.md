# Radar Sweep #154 — Local Homology of Path Complexes (`arXiv:2611.41724`)

- **Date:** 2026-12-01
- **Paper:** Jian Liu & Kefeng Liu, *"On the local homology of path complexes"* (`arXiv:2611.41724`)
- **Contribution:** `contributions/2026-12-01_local_glmy_shared_gluing_shell_and_filtration/` (Contrib #157, `OPP-2026-12-01-177`)
- **Key Verified Resolutions (3 of 5 Explicit Open Questions in Section 11):**
  1. **Resolution of `Question 11.3` (Shared-Endpoint Gluing):** Proves the Functional Shared-Endpoint Mapping-Cone Theorem: for any right-closed $B_0 \subseteq B$ and arbitrary many-to-one digraph morphism $g : B_0 \to A$, $\Omega_*(A \cup_g B) \cong \operatorname{Cone}(-g_\#, j_B)$ and $Q_*(G, T) \cong \operatorname{Cone}(f_T)$ (verified over exact $\mathbb{Q}$ on 8 shared-endpoint digraphs + explicit homotopy $\partial h + h\partial = j_B - g_\#$), plus minimal 4-vertex obstructions (`P_2 * P_2` and `Open fan diamond`) showing both hypotheses are sharp.
  2. **Resolution of `Question 11.2` (Stabilization Radius):** Proves exact Critical-Sphere Decomposition $\Omega_{r+1}(P_{r+1}) = \Omega_{r+1}(P_r) + \Omega_{r+1}(P_{r+1}-T) + \Omega^{\mathrm{crit}}_{r+1}(P,T)$ supported solely on $d(a,T)+d(b,T)=r+1$ with unique shell-contact index $i^*=d(b,T)$, giving the exact N&S injectivity criterion and $r=1$ diamond classification.
  3. **Resolution of `Question 11.4` (Filtration Deletion):** Proves interaction-complex acyclicity through degree $r$ reduces exactly to local-ball events $E_{r+1}(T)$ (and fixed $3^n$-box events $E_{\mathrm{box}}(T)$ in $\mathbb{Z}^n$), verified on a 10-step filtration (`6/10` events, `4/4` non-events invariant).
- **Verification:** `verify_local_glmy_questions.py` (`OVERALL: ALL PASS`, SHA-256 `ebc21337af0a80f2ab1aefad9eca814cc9347a680f655d375e681ad85a22f92c`) + `LocalGLMYQuestions.lean` (`7/7` thms, `4/7` 0-axiom, `0 Classical.choice`).
