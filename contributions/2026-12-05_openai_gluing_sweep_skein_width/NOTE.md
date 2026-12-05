# Cycle #420 — OpenAI Family 381 (Paper 2): Gluing, Sweep Operators & Skein Width in Dimension Four (`openai/math` Commit `231fff3d`)

- **Paper:** *Gluing, sweep operators and skein width in dimension four* (OpenAI, Dec 4–5, 2026, `openai/math` Family 381 #2 of 6)
- **Domain / Scope:** `math.GT` (`OV=0` untouched target)
- **Core Theorem (`thm:derived-surgery-exclusion`):** Construct a derived gluing theory for framed Khovanov skein lasagna modules. If $W$ is obtained by framed surgery on $r$ disjoint loops in $\#^r(S^1 \times S^3)$ with homology column matrix $A \in M_r(\mathbb{Z})$ and $\det A \ne 0$, then the unlifted puncture evaluation at the empty link satisfies
  $$\dim_{\mathbb{C}} H^0 K_{W^\circ}(e) = |\det A| = |H_1(W;\mathbb{Z})|, \qquad H^{h\ne 0} K_{W^\circ}(e) = 0,$$
  with basis indexed by $H_2(W;\mathbb{Z}) \cong \mathbb{Z}^r / A^{\mathsf T}\mathbb{Z}^r$ (products of dotted meridian spheres). Consequently (`Theorem eval:seed`), any homotopy $4$-sphere admitting a handle decomposition without $1$-handles has $(\dim H^0 K_P)^2 = 1 \implies \dim H^0 K_P = 1$.

## Verified Algebraic & Combinatorial Identities
1. **Surgery Determinant & Integral Cokernel Order:** Exact Bareiss determinant vs reduced lattice cokernel enumeration for unimodular (`det=1`) and finite-order (`|det|=6, 14`, plus $3\times 3$ tridiagonal `det=4`) presentations, plus rational Gaussian elimination confirming $A(U_i D_i^{-1}) = 0 \implies U_i = 0$ and constructive Lean Cramér identity $(\det A)\, u_1 = 0$.
2. **Centered Bidegrees & Mixed Blue–Red Calculus (`lem:bare-disk-substitution`):** Verified $\delta = h + q$ invariance under writhe centering $(w/2, -w/2)$ and crossings $(\pm 1/2, \mp 1/2)$, curl sign-cancellation $(\pm 1/2, \mp 3/2)$, ghost class $b = (-1,-2)$ degree-$(2,2)$ shift, and digon splitting $(q+q^{-1})^r$ binomial sums $2^r$.
3. **Rank-2 $\mathrm{GL}_2$ Torus Sweep Trace Identities:** Proved both the Newton trace-determinant identity $(\operatorname{tr} M)^2 - \operatorname{tr}(M^2) = 2\det M$ and all 4 matrix entries of Cayley–Hamilton $M^2 - (\operatorname{tr} M)M + (\det M)I_2 = 0$ universally over `Int` and verified over $M_2(\mathbb{Q})$.

## Verification Summary
- Python verifier (`python -W error`, pure-stdlib zero-float): `verify_openai_gluing_sweep_skein_width.py` -> `OVERALL: ALL PASS` (`CERT_SHA256` recorded in `cert_openai_gluing_sweep_skein_width.json`)
- Lean 4.36.0 (`-DwarningAsError=true`): `OpenAiGluingSweepSkeinWidth.lean` -> `20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`
