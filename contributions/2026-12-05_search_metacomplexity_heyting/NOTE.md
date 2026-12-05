# Metacomplexity & Heyting Algebra of Verifiable Search Problems (`arXiv:2611.25046`)

- **Paper:** Shalev Ben-David and M. H. Ebtehaj, *The Metacomplexity Structure of Search Problems* (`arXiv:2611.25046`).
- **Source inspected:** `main.tex` (`1-600`)
- **Core Structural & Logic Discoveries:**
  1. **Verifiable Search Problems Form a Distributive Preorder Lattice (`Section  intro/StructuralSearch`):**
     Unlike decision languages, verifiable search problems $\mathsf{Verifiable} \subseteq \mathcal{P}(\Sigma^* \times \Sigma^*)$ admit both binary joins $S_0 \vee S_1 = \{(\langle x,b\rangle, y) : (x,y)\in S_b\}$ ("adversary chooses") and binary meets $S_0 \wedge S_1 = \{(\langle x_0,x_1\rangle,\langle y,b\rangle) : (x_b,y)\in S_b\}$ ("algorithm chooses"), distributing over one another under polynomial-time mapping reductions $(F, G)$.
  2. **Ideal Completion Is a Complete Heyting Algebra / Locale (`thm:main`):**
     Upward/downward-closed join-ideals (= complexity classes) form a complete Heyting algebra with bottom $\mathsf{FP}$ and top $\mathsf{Verifiable}$, where Heyting implication $\mathsf{A} \to \mathsf{B}$ corresponds exactly to refuting polynomial-time reductions $R \to_k S$ (`def:IntroGradedArrow`), and Heyting negation $\neg \mathsf{A} = \mathsf{A} \to \mathsf{FP}$ corresponds to refuting algorithms $\neg_k S$ for $S \in \mathsf{A}$.
  3. **Black-Box Intuitionistic Complexity Laws (`cor:intuitionistic`):**
     Every valid theorem of intuitionistic propositional logic transfers automatically to complexity classes of search problems: $\mathsf{C} \cap \neg \mathsf{C} = \mathsf{FP}$ (a search problem reducing to both $S$ and $\neg_k S$ is in $\mathsf{FP}$), $\mathsf{C} \subseteq \neg\neg\mathsf{C}$, $\neg\neg\neg\mathsf{C} = \neg\mathsf{C}$, currying $((\mathsf{A}\cap\mathsf{B})\to\mathsf{C}) = (\mathsf{A}\to(\mathsf{B}\to\mathsf{C}))$, plus spatial prime-ideal dichotomies into $(\mathsf{FP}/\mathrm{poly})_{\mathrm{io}}$ and infinitely-often heuristic classes.
- **Artifacts:**
  - Exact lattice/Heyting verifier: `verify_search_metacomplexity_heyting.py`
  - Zero-axiom Lean 4 formalization: `SearchMetacomplexityHeyting.lean`
