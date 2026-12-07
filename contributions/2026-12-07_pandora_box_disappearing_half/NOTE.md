# Cycle #1387 — Pandora's Box with Disappearing Boxes: An Unconditional Half and Its Limits

- **Source:** [arXiv:2612.07197](https://arxiv.org/abs/2612.07197) (`cs.DS` / `cs.GT`)
- **Author:** Nanda Kishore B
- **Scope:** Exact rational (`fractions.Fraction`) verification via Markov-chain dynamic programming of Lemma `lem:cov` ($\mathbb{E}[\Pi_k \mid C_k = c]$ nonincreasing in opening count $c$ and positive correlation $\mathbb{E}[x^{C_k}\Pi_k] \ge \mathbb{E}[x^{C_k}]\mathbb{E}[\Pi_k]$), Remark `rem:step2` acceptance-product bound, Lemma `lem:countingid` ($\mathbb{E}[x^{-C}] = 1 + n(1-x)/x$), and Theorem `thm:main` threshold rule $\mathbb{E}[u(\mathrm{ALG}(t^*))] \ge t^* \ge \mathrm{OPT}/2$ on explicit instances, plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_pandora_box_disappearing_half.py`](verify_pandora_box_disappearing_half.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`PandoraBoxDisappearingHalf.lean`](lean/PandoraBoxDisappearingHalf.lean)
