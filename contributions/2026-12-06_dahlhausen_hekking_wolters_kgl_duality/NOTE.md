# Grothendieck Duality for $\mathrm{KGL}$-Modules in Motivic Homotopy Theory (`arXiv:2508.00064`, Cycle #1068)

- **Paper:** *Duality for KGL-modules in motivic homotopy theory*, Christian Dahlhausen, Jeroen Hekking, and Storm Wolters (`arXiv:2508.00064`).
- **Core Results:**
  1. **Internal Hom Equivalence (Thm. A(1)):** For any finite-dimensional quasi-excellent scheme $S$ of characteristic zero, the canonical map $\lambda_S : \mathrm{KGL}_S \to \underline{\mathrm{Hom}}_{\mathrm{KM}(S)}(\mathrm{GGL}_S, \mathrm{GGL}_S)$ is an equivalence in $\mathrm{KM}(S) = \mathrm{Mod}_{\mathrm{KGL}_S}(\mathrm{SH}(S))$.
  2. **Constructibility & Biduality (Thm. A(2)-(3)):** $\mathrm{GGL}_S$ is constructible and dualizing on $\mathrm{KM}_c(S)$: the endofunctor $M \mapsto \underline{\mathrm{Hom}}_{\mathrm{KM}(S)}(M, \mathrm{GGL}_S)$ is a self-inverse anti-equivalence.
  3. **cdh-Stalk Reduction:** Lifting $\lambda_S$ to a morphism of cdh-sheaves reduces the equivalence to Henselian valuation rings, which in characteristic zero are filtered colimits of regular rings via resolution of singularities where $K \simeq G$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_dahlhausen_hekking_wolters_kgl_duality.py`) + 20-theorem constructive Lean 4.36.0 proof (`DahlhausenHekkingWoltersKglDuality.lean`, `0 Classical.choice`, `0 sorry`).
