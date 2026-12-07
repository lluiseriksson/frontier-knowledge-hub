# Cycle #1364 — Settling the Approximability of $k$-Set Packing and $k$-Dimensional Matching

- **Source:** [arXiv:2612.07662](https://arxiv.org/abs/2612.07662) (`cs.DS` / `cs.CC`)
- **Authors:** MohammadTaghi Hajiaghayi, Danny Mittal
- **Scope:** Exact rational (`fractions.Fraction`, zero float) verification of Theorem `thm:unweighted` ($\frac{A_1(\ell)(k+\ell)}{1-1/k} = \frac{k}{4}+O(\sqrt{k})$ across $k \in [2, 200]$), `lem:shifting` weight-bucket overhead, and explicit finite-field construction over $\mathbb{F}_{p^m}$ of the $\mathbb{F}_p$-affine map group $\mathcal{X}$ ($|\mathcal{X}|=q^{m+1}$) and covering homomorphism list of exact size $\Lambda=(q+mq/p+m+1)(q-1)$ (`lem:covering`), plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction` & $\mathbb{F}_q$ arithmetic): [`verify_k_set_packing_approximability.py`](verify_k_set_packing_approximability.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`KSetPackingApproximability.lean`](lean/KSetPackingApproximability.lean)
