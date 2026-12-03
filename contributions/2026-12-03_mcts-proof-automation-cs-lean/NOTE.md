# Ad Hoc Proof Automation via MCTS: Constructive Lean 4 Zero-Axiom [] Universal Preordered Lemma-Chain Soundness, Universal 2D Cauchy--Schwarz via Lagrange Identity & Zero-Axiom [] Kernel

- **Original Paper:** Michael Feischl, Philipp Grohs, Panagiotis Paraschis, [arXiv:2612.03569](https://arxiv.org/abs/2612.03569)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`756042f2c66a28a3`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mcts_proof_automation_cs.py`](src/verify_mcts_proof_automation_cs.py), [`lean/MctsProofAutomationCs.lean`](lean/MctsProofAutomationCs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael Feischl, Philipp Grohs, and Panagiotis Paraschis ([arXiv:2612.03569](https://arxiv.org/abs/2612.03569), *Ad hoc proof automation via Monte Carlo tree search*) model automated estimate proofs (Sobolev multiplication & Gowers-norm iterated Cauchy--Schwarz) as MCTS trajectories over a preordered lemma state space.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Preordered MCTS Proof-Chain Soundness (`ProofChain R a b -> R a b` on ANY preordered state space), Universal 2D Cauchy--Schwarz via Exact Lagrange Identity (`(a1^2+a2^2)(b1^2+b2^2) - (a1*b1+a2*b2)^2 = (a1*b2-a2*b1)^2 >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively both MCTS trajectory soundness and the core Cauchy--Schwarz lemma.
2. **Exact-Q Lagrange-Identity Cauchy--Schwarz Gap Audit (Python `0/0/0`):** verifies exact rational residual identity.
