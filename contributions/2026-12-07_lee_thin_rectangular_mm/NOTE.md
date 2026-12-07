# Optimal Bilinear Complexity for Thin Rectangular Matrix Multiplication (arXiv:2612.07975)

- **Author:** Keewoo Lee (`cs.CC`)
- **Pure-stdlib zero-float verifier:** [verify_lee_thin_rectangular_mm.py](verify_lee_thin_rectangular_mm.py) — `20/20` exact polynomial-ring, tensor-power, and $\mathbb{F}_2$ dense-extraction checks pass (`CERT_SHA256=2de9e664671a138f670ad569a09b615d68fa6414720590b43ed7e8af6cc71907`).
  - Verifies Schönhage's five-product encoding `eq:U` over $\mathbb{Z}[x, a, b, c]$ ($\widetilde{T}(x) = x^2 T + x^3 H(x)$ with zero degree-0/1 leakage), proves `lem:exact` identically over all $5^M$ summands for $M \in \{2,3\}$ across every admissible $(m, w)$ pair with surviving rank $\le W_{\ge m} = \sum_{\ell=m}^M \binom{M}{\ell} 4^\ell$, checks deterministic `prop:dense` and `lem:mix` extraction parameters and explicit $\mathbb{F}_2$ full-rank matrix construction, and establishes rational power brackets $14/85 < 2/(5\log_2 5) < 2/11$ via $5^5 > 2^{11}$ and $5^7 < 2^{17}$.
- **Lean 4.36.0 kernel:** [LeeThinRectangularMm.lean](lean/LeeThinRectangularMm.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
