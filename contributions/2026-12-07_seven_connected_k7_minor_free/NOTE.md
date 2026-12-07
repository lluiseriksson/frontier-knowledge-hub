# Cycle #1368 — Large Seven-Connected Graphs with No $K_7$ Minor Are Two-Apex

- **Source:** [arXiv:2612.07532](https://arxiv.org/abs/2612.07532) (`math.CO`)
- **Author:** Cavit Erginsoy
- **Scope:** Exact integer verification of Corollary `cor:edges` (`|E(G)| <= 5n - 15` attained by $G \cong K_2 \vee H$ for 5-connected planar triangulations $H$), Corollary `cor:deg8` ($\ge 12$ degree-$7$ vertices forced by $\sum (6 - d_H(v)) = 12$ and impossibility of $1$-apex graphs), explicit icosahedral and double-antiprism witnesses, plus `lem:low-contact` and `lem:single-vortex-surgery` structural constants and 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_seven_connected_k7_minor_free.py`](verify_seven_connected_k7_minor_free.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`SevenConnectedK7MinorFree.lean`](lean/SevenConnectedK7MinorFree.lean)
