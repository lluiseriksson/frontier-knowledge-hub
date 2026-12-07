# Cycle #1361 — Every Flow-Admissible Signed Graph Has a Nowhere-Zero 8-Flow

- **Source:** [arXiv:2612.06685](https://arxiv.org/abs/2612.06685) (`math.CO`)
- **Authors:** Henry Echeverría, Owen Henderschedt
- **Scope:** Exact integer verification of the Cut-Piece Extension Lemma (`lem:piece-extension`) across light ($|s| \in \{2,4\}$) and heavy ($|h|=6$) boundaries, $\mathbb{Z}_6 \to$ nowhere-zero $8$-flow ($\{\pm 1,\dots,\pm 7\}$) lifting, explicit signed $K_4$ & cubic dumbbell/cut-piece $8$-flow and balanced $\mathbb{Z}_2\times\mathbb{Z}_3$-flow witnesses, plus exhaustive $3^n$ Tutte $d$-factor checks (`thm:tutte`) and 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_signed_graph_nowhere_zero_8_flow.py`](verify_signed_graph_nowhere_zero_8_flow.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`SignedGraphNowhereZero8Flow.lean`](lean/SignedGraphNowhereZero8Flow.lean)
