# Recognizing CGW Categories Among Pointed Stable Double Segal Spaces (arXiv:2607.12327)

- **Authors:** Julia E. Bergner, Brandon T. Shapiro, Inna Zakharevich, *Recognizing CGW categories among pointed stable double Segal spaces*, arXiv:2607.12327 (`math.AT`, `math.CT`, `math.KT`).
- **Core Results:**
  1. **Double Nerve of Reverse CGW Categories (`Proposition`):** Dualizing the vertical direction of a Campbell–Zakharevich CGW category yields a *reverse CGW category* whose bicartesian-like mixed spans and mixed cospans uniquely determine distinguished squares, and proves its double nerve is a pointed stable double Segal space feeding the $S_\bullet$-construction to $2$-Segal / decomposition spaces.
  2. **Classifying Diagram Recognition Theorem (`Theorem`):** Introduces the classifying diagram $N^\square \mathbb{D}$ (taking values in triple categories / double Segal spaces) for double categories $\mathbb{D}$ with shared isomorphisms (generalizing Rezk's complete Segal classifying diagram $N\mathcal{C}$), proving:
     - For any CGW category $\mathbb{D}$, $N^\square \mathbb{D}$ is a pointed stable double Segal space;
     - Conversely, if $\mathbb{D}$ has shared isomorphisms, all horizontal morphisms monic, and all vertical morphisms epic, and $N^\square \mathbb{D}$ is a pointed stable double Segal space, then $\mathbb{D}$ is a CGW category.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_cgw_pointed_double_segal.py`) testing Campbell–Zakharevich CGW finite-set category ($\mathrm{FinSet}$ injections/complements bicartesian squares, complement involution identities), $S_\bullet$ upper-triangular index size $n(n+1)/2$, Rezk classifying-diagram Segal product counts, and mixed span/cospan determinacy.
  - Axiom-free Lean 4.36.0 formalization (`CgwPointedDoubleSegal.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
