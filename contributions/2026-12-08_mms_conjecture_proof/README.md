# Proof of the Manickam-Miklós-Singhi Conjecture (`arXiv:2612.08455`)

**Paper:** *Proof of the MMS conjecture* (Elizaveta Iarovikova, Andrey Kupavskii, Anyuan Tian, arXiv:2612.08455).

## Verified Mathematical Content

1. **Johnson/Kneser Variance Bound (`prop:variance`, `positive`):** Exact $\mathbb{Q}$ verification of Delsarte eigenvalues and positive-part inequality $\frac{r(N-r-1)}{N(N-1)}\mathbb{E} Y_+^2 \le (\mathbb{E} Y_+)^2 - \frac{r}{N-1}\mathbb{E}Y\mathbb{E}Y_+$ with sharpness equality.
2. **Adversarial & Extremal Bounds (`conj:mms`, `prop:reduction`):** Exact combinatorial verification of star minimum $\binom{n-1}{k-1}$ for $n \ge 4k$, $n=3k+1$ counterexample ($35 < 36$), $n=2k+1$ sharpness ratio $(k+1)/(2k)$, and moment-comparison endpoint bounds.

## Verification Artifacts

- `verify_mms_conjecture_proof.py` — Pure-stdlib exact $\mathbb{Q}$ verifier (`python -W error`).
- `lean/MmsConjectureProof.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).
