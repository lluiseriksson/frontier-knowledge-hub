# A Bordism Perspective on Ends of Manifolds (Mezher, `arXiv:2611.23166`)

- **Cycle:** `970`
- **Date:** `2026-12-06`
- **Paper:** *A bordism perspective on ends of manifolds* (`main.tex`)
- **Author:** Fadi Mezher
- **ArXiv:** `2611.23166` (`math.AT`)
- **Primary Lemma:** `mezher_bordism_ends_manifolds`
- **Verification:** `OVH Python (verify_mezher_bordism_ends_manifolds.py, -W error) + Lean 4.36.0 (MezherBordismEndsManifolds.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Bordism-End & Pro-End Factoring (`Theorem thmA`):**
   Assembles $W \mapsto \{\partial K_i\}$ and $W \mapsto \{W \setminus K_i\}$ into functors $\mathrm{End}_{\mathrm{bord}} \colon \mathrm{Mfld}_d \to \mathrm{PSh}^\mathbb{N}(\mathbf{Bord}_d)$ and $\mathrm{End}_{\mathrm{pro}} \colon \mathrm{Mfld}_d \to \mathrm{Cosp}(\mathrm{Pro}(\mathcal{S}))$ from smooth $d$-manifolds and embeddings, factoring $\mathrm{End}_{\mathrm{pro}}$ canonically through $\mathrm{End}_{\mathrm{bord}}$.
2. **Formal Reconstruction of Open Manifolds (`Theorem thmB`):**
   $\mathrm{interior}_! \colon \mathrm{PSh}^\mathbb{N}(\mathrm{Mfld}^{\mathrm{cpt}}_d) \xrightarrow{\sim} \mathrm{Mfld}_d$ is an equivalence of $\infty$-categories whose inverse is the compact-exhaustion functor $\mathrm{Exh}(M) \simeq \{K_i\}$.
3. **Interior-of-Compact Pullback & Diffeomorphism Fiber Sequence (`Theorems thmC & thmD`):**
   $\mathrm{Mfld}^{\mathrm{cpt}}_d \simeq \mathrm{Bord}_d \times_{\mathrm{PSh}^\mathbb{N}(\mathrm{Bord}_d)} \mathrm{Mfld}_d$ is a pullback square of $\infty$-categories (so $M$ is diffeomorphic to the interior of a compact manifold iff $\mathrm{End}_{\mathrm{bord}}(M)$ is representable), yielding a fiber sequence relating $\bigsqcup_{[W, \mathrm{End}_{\mathrm{bord}}(W) \simeq Z]} B\mathrm{Diff}_c(W) \to \bigsqcup_{[W]} B\mathrm{Diff}(W) \to \{Z\}$.
