# Tableau Consequence Under Positive Contexts: Walukiewicz Completeness (arXiv:2611.30009)

- **Paper:** *Tableau Consequence under Positive Contexts: A Reconstruction of Walukiewicz's Completeness Proof* (Kuniaki Tamura, Tokyo, 2026)
- **Source inspected:** `Tamura_Kozen_Completeness_20261123.tex` (`1-600`)
- **Domain:** Modal $\mu$-calculus, Kozen's axiomatisation ($\mathsf{Koz}$), canonical tableaux, parity games

## Core Mathematical & Proof-Theoretic Takeaways

1. **Positive-Context Lifting Theorem (`Theorem thm:positive-context-closure`, `Corollary cor:pcc-anf`):**
   - Under explicit syntactic cleanness/positivity hypotheses, any tableau consequence $\mathcal{T}_B \Rightarrow \mathcal{T}_C$ lifts through any positive context $A(X)$ to $\mathcal{T}_{A(B)} \Rightarrow \mathcal{T}_{A(C)}$, without requiring $B$ or $C$ to be in automaton normal form (ANF).
   - Resolves trace-merging conflicts via an **older-wins birth-time rule** that stabilizes overlapping trace ownership across regenerated copies, yielding bidirectional ANF replacement inside positive contexts.
2. **One-Step Saturation & Guarded Acyclicity (`Section 3.1`, `Lemma lem:acyclic`, `Lemma lem:outermost`):**
   - Contracts all non-modal transitions (`\/` via choice function $c$, `/\`, $\eta x.\varphi_x \to \varphi_x$, regeneration $x \to \varphi_x$) into one macro-step recorded by the edge trace relation $R_c(\Gamma) \subseteq \Gamma \times M_c(\Gamma) \times \mathcal{P}(\mathrm{Bound}(\Gamma_0))$.
   - **Acyclicity & Outermost Variable:** Every step outside regeneration strictly shrinks formula size, while guardedness prevents any regeneration $z \to \varphi_z$ from returning without entering a modal $\nabla\Psi$ (out-degree $0$ in $E_c$). Hence $\mathrm{Reg}^\infty(\tau) \neq \emptyset$ has a unique $\sqsubseteq$-least (outermost) variable $x$ whose parity governs $\mu/\nu$ trace winning.
3. **Evaluation Parity Encoding & Cover Modality (`Theorem thm:eval-adequacy`, `Section 2.2`):**
   - Encoding binder nesting depth $d(x)$ as $\Omega(x, w) = 2(N - d(x))$ for $\mu$-binders and $2(N - d(x)) + 1$ for $\nu$-binders (`max Inf even` iff $\eta_x = \mu$) aligns the $\sqsubseteq$-least infinitely-often variable with maximal priority, reducing infinite canonical refutation games (`Claim (e)`) to finite deterministic parity games.
4. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float finite models of De Morgan involution ($\sim\sim\varphi = \varphi$), $\mu$-calculus syntactic size decrease outside regeneration, nested-depth parity priority ordering $\Omega(d, \eta)$, choice-function DAG saturation $E_c$, and older-wins birth-order tie-breaking.
