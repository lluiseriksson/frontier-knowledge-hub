# Cycle #2100 — MedNav Exclusive Reachable Coding Partition & Minimax Question Selection (`arXiv:2612.11687`)

- **Paper:** Amir Aghdam, Shawn Bonk, Mahdi Alizadeh, *MedNav: Navigating Guideline Graphs for Evidence-Grounded Surgical Procedure Coding*, [`arXiv:2612.11687`](https://arxiv.org/abs/2612.11687) (`cs.CL`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact integer verifier: [`verify_mednav_exclusive_guideline_coding.py`](./verify_mednav_exclusive_guideline_coding.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MednavExclusiveGuidelineCoding.lean`](./lean/MednavExclusiveGuidelineCoding.lean)

## Verified Core Results
1. **Tri-Outcome State Partition (`eq:select`, `eq:outcome`):** Exact combinatorial verification over `(t_cnt, u_cnt)` pairs (`|T_F|`, `|U_F|`) confirming mutually exclusive exhaustive dispatch (`code` iff `t_cnt=1 /\ u_cnt=0`, `ask` iff `u_cnt > 0`, `refer` iff `t_cnt=0 /\ u_cnt=0`, fallback otherwise).
2. **Minimax Worst-Case Branch Candidate Shrinkage (`eq:question`):** Exact check that greedy branch splitting strictly decreases `max_v |C(alpha[phi <- v])|` whenever a balanced binary partition exists.
