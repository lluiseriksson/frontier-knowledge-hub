# Compositional Temporal Specifications for Interaction Trees (`arXiv:2611.27553`)

- **Paper:** Linyu Yang, Jianwei Yin, and Mingshuai Chen (Zhejiang University), *Compositional Temporal Specifications for Interaction Trees* (`arXiv:2611.27553`).
- **Core Formal Logic & Verification Mechanisms:**
  1. **Shallow-Embedded `iBuchi` Choice-Tree Domain & Three-Star LTL Encoding (`sec:iauto`, `fig:ibuchi-constructs`):**
     Models event-predicate assertions via `Char E` (`ChrPrd`, `ChrWld`, `ChrNon`, `ChrAnd`, `ChrOr`) inside `iBuchi E R := ctree (EvRx E) (Index.B2 +' Index.BN) R`. Supports finite Kleene repetition ($r^\blacklozenge$ via `brN`), coinductive possibly-terminating loop ($r^\star$), strictly diverging repetition ($r^\circledast$), synchronous conjunction (`&`), and derived LTL modalities $\mathbf{G}\,r = r^\star$, $r\,\mathbf{U}\,s = r^\blacklozenge \,\text{\texttt{++}}\, s$, $r\,\mathbf{W}\,s = r^\star \,\text{\texttt{++}}\, s$, $\mathbf{F}\,r = ((\neg r)\,\mathbf{U}\,r)\,\text{\texttt{++}}\,\mathsf{any}$, and $\mathbf{X}\,r = \mathsf{wc}\,\text{\texttt{++}}\,r\,\text{\texttt{++}}\,\mathsf{any}$.
  2. **Trace/Tree Satisfaction & Preorder Hierarchy (`sec:reasoning`, `TrSat-Bind`, `TrSat-Iter-Nonempty`, `fig:ibuchi-orders`):**
     Defines coinductive strong similarity `embed tc ⊨ rx` over `SatL` and universally lifts to `tr [tr⊨] rx` over trace refinements `tc ⊑ tr`. Proves compositional sequencing (`TrSat-Bind`), guarded iteration (`TrSat-Iter-Nonempty`), and the 8-order refinement lattice linking strong bisimilarity, character-aware simulation, and semantic trace inclusion $P \subseteq Q$.
  3. **Dijkstra Monads Forever & Guardedness-Safe Future Conditions (`sec:dijkstra`, `encode_ftr`, `generated_ftr_vc`):**
     Overcomes Rocq's cofixpoint guardedness rejection on `CoFixpoint gen_spec` beneath `&` by replacing infinite trace generation with a structural recursion `Fixpoint gen_spec` quantified over every finite prefix `el : ev_list E` in `encode_ftr` / `generated_ftr_vc`, preserving compositional WP rules (`generated_ftr_vc_ret`, `generated_ftr_vc_bind_trigger`).
- **Artifacts:**
  - Exact trace/CharSat/LTL & guarded prefix-generator verifier: `verify_itrees_ibuchi_temporal_logic.py`
  - Zero-axiom Lean 4 formalization: `ItreesIbuchiTemporalLogic.lean`
