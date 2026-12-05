# Cycle #564 — Automorphism Groups of Models of Set Theory

- **arXiv:** [`2611.41031`](https://arxiv.org/abs/2611.41031) ([math.LO])
- **Author:** Ali Enayat (University of Gothenburg)
- **Domain:** Model Theory of Set Theory / Automorphism Groups / Non-Well-Founded Sets / Peano Arithmetic
- **Slug:** `set_theory_model_automorphisms`

## Paper Summary & Model-Theoretic Verification Findings

Assuming the consistency of $\mathsf{ZF}$, Enayat completely characterizes the automorphism-group spectra of extensions of $\mathsf{ZFC}$, $\mathsf{ZF}+\mathsf{LM}$, $\mathsf{ZF}+\mathsf{V=OD}$, and set theory without Foundation ($\mathsf{ZFC}^{-\mathsf{Found}}$):

1. **Right-Orderable Spectrum & Choice/LM Rigidity Dichotomy (`Thm. A`, `Cor. od-spectrum`, `Prop. faithful`, `Cor. choice-spectrum`):**
   - Proves $\mathcal{G}_{\mathrm{r}} = \mathcal{G}(\mathsf{PA}) = \mathcal{G}(\mathsf{ZF}+\mathsf{V=OD}) = \mathcal{G}(\mathsf{ZFC}) = \mathcal{G}(\mathsf{ZF}+\mathsf{LM}) \subsetneq \mathcal{G}(\mathsf{ZF}) \subseteq \mathsf{Grp}$ by combining Kunen induced expansions (`Def. kunen`), definable Skolem reconstructions (`Thm. kunen-reconstruction`), Kossak–Schmerl arithmetic realizations, and faithful action on linear ordinal orderings (`Prop. faithful`).
   - Verified Ackermann bit-coding $a E b \iff (\lfloor b/2^a \rfloor \bmod 2 = 1)$ isomorphism $(V_\omega, \in) \cong (\mathbb{N}, E)$ (`eq:ack`), including extensionality, strict rank descent ($a E b \implies a < b$), and hereditarily finite closure $\{0,\dots,15\} \cong V_3$.
   - Verified the Cohn–Conrad torsion-free obstruction (`Thm. orderability`): any torsion element $g \neq 1$ with $g^k = 1$ destroys any right-invariant linear order ($1 < g \implies 1 < g < \dots < g^k = 1$), separating $\mathsf{ZFC}$ from Cohen's order-two automorphisms of $\mathsf{ZF}$ models and Frucht graph realizations in $\mathsf{ZFC}^{-\mathsf{Found}}$.
2. **Tzouvaras Completion & Unique Automorphism Extension (`Def. completion`, `Prop. completion-aut`, `Lem. bounded`, `Lem. axioms`):**
   - Implemented exact tagged Tzouvaras completions $D(\mathcal{G}) = \mathcal{P}(G)\setminus\{x_E : x \in G\}$ on finite extensional digraphs: verified extensionality preservation, exact cardinality doubling step $|G_{\alpha+1}| = 2^{|G_\alpha|}$ on finite stages, end extension, and unique bijection extension $h_{\alpha+1}(\langle 1, S \rangle) = \langle 1, h_\alpha[S] \rangle$.
3. **Enayat–Schmerl–Visser Seed Digraph Recovery (`Sec. 5.2`, `Lem. seed`, `Thm. B`):**
   - Built finite-depth realizations of the ESV seed digraph $\mathcal{G}(\mathcal{A}) = \omega \sqcup (A \times \omega) \sqcup (F \times \omega)$ for graphs ($C_3$, $C_4$, $C_5$, and Frucht 6-vertex/7-vertex asymmetric graphs): verified exact extensionality across $\omega$, $G_{\mathrm{v}}$, $G_{\mathrm{e}}$, invariant $|u_E \cap G_{\mathrm{v}}| \in \{0, 1, 2\}$, rigid $\omega$-pinning $|(a_n)_E \cap \omega| = 1$, and exact automorphism isomorphism $\operatorname{Aut}(\mathcal{G}(\mathcal{A})) \cong \operatorname{Aut}(\mathcal{A})$.

## Verification Artifacts

- [`SetTheoryModelAutomorphisms.lean`](SetTheoryModelAutomorphisms.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) proving Ackermann rank strict descent & empty/singleton bit-encodings, Cohn–Conrad strict right-order monotonicity forbidding finite-order elements, Tzouvaras cardinality conservation $|G_{\alpha+1}| = 2^{|G_\alpha|}$ & uniqueness via extensionality, and ESV seed-digraph $|u_E|$ / $|u_E \cap G_{\mathrm{v}}|$ partition disjointness ($|\omega_E| \ge 0$, $|(a_n)_E| = 2 \neq 3 = |(e_n)_E|$).
- [`verify_set_theory_model_automorphisms.py`](verify_set_theory_model_automorphisms.py): Pure-stdlib exact integer/set/graph verifier (`python3 -W error`, zero floats) validating Ackermann coding up to $V_4$ subsets, exhaustive torsion/right-order checks on finite groups ($C_2, C_3, S_3$) vs $(\mathbb{Z}, +)$, Tzouvaras completion unique automorphism extension, and exact graph-automorphism isomorphism $\operatorname{Aut}(\mathcal{G}_{\le M}(\mathcal{A})) \cong \operatorname{Aut}(\mathcal{A})$ across asymmetric and cyclic graphs.
