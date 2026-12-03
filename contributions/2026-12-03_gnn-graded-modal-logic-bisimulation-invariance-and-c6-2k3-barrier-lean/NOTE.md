# Modal Logic & Graph Neural Networks: Constructive Lean 4 Arbitrary-Depth GNN & Graded Modal Logic Counting-Bisimulation Invariance + Universal C_6 vs 2K_3 Barrier

- **Original Paper:** Antti Kuusito & Carsten Lutz, [arXiv:2612.02011](https://arxiv.org/abs/2612.02011)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`18de1600252c7b85`), Lean 4.36.0 `3/3` (`[propext]` only, `0 Classical.choice`)
- **Files:** [`src/verify_gnn_modal_logic.py`](src/verify_gnn_modal_logic.py), [`lean/GNNModalLogic.lean`](lean/GNNModalLogic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antti Kuusito and Carsten Lutz ([arXiv:2612.02011](https://arxiv.org/abs/2612.02011), *Where Modal Logic Meets Machine Learning: Graph Neural Networks*) survey the deep correspondence between message-passing GNNs, graded modal logic (GML), and the 1-WL color-refinement expressivity barrier.

## Our Verified Contribution

1. **Arbitrary-Depth GNN & Graded Modal Logic Counting-Bisimulation Invariance + Universal `C_6` vs `2 K_3` Barrier (Lean 4 `3/3`, `[propext]` only, `0 Classical.choice`):** Proves constructively: (a) for EVERY sum-aggregation message-passing GNN `(init, upd, msg)`, EVERY depth `t : Nat`, and EVERY counting bisimulation `CountBisim G1 G2 R`, `R u v → gnnState G1 t u = gnnState G2 t v`; (b) for EVERY graded modal logic formula `φ : GML` (`atom, neg, conj, geq k`), `R u v → gmlEval G1 u φ = gmlEval G2 v φ`; and (c) by exhibiting `CountBisim graphC6 graph2K3 (fun _ _ => True)`, proves that NO anonymous GNN of ANY depth and NO GML formula of ANY quantifier rank can distinguish ANY node of `C_6` from ANY node of `2 K_3`!
2. **51-Check GNN/GML `C_6` vs `2 K_3` & Marked-Triangle Separation Audit (Python `0/0/0`):** Audits 27 8-round GNN parameterizations and 24 nested GML formulas confirming indistinguishability on anonymous `C_6` vs `2 K_3`, plus an explicit GML formula separating them once a single node is marked.
