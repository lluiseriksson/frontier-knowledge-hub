# Simple Tensor Modules over Contact Superconformal Algebras $\mathcal K(n)$ for $n \ge 4$ (`arXiv:2612.11114`)

- **Paper:** *Simple modules over the contact superconformal algebras $\mathcal K(n)$ for $n \ge 4$* — Jinxin Hu, Rencai Lü (`math.RT`, `math-ph`).
- **Core results verified:**
  1. **Grassmann–Laurent contact distribution $\mathcal K(1,n)$ (`Section 1` & `Section 2`):** On $A_{1,n} = \mathbb C[t^{\pm 1}] \otimes \Lambda(n)$ with odd generators $\xi_1,\dots,\xi_n$, verified left odd derivation graded Leibniz rule $\partial_{\xi_i}(ab) = (\partial_{\xi_i} a)b + (-1)^{|a|} a (\partial_{\xi_i} b)$, nilpotency $\partial_{\xi_i}^2 = 0$, and contact vector field supercommutator $[\mathscr D_i, \mathscr D_j] = 2 \delta_{ij} \partial_t$.
  2. **$\mathbb Z_2$-graded Grassmann dimensions & $\mathfrak{cso}(n)$ Lie structure (`Section 1`):** Verified $\dim \Lambda(n) = 2^n$, equal even/odd sector dimensions $\dim \Lambda(n)_{\bar 0} = \dim \Lambda(n)_{\bar 1} = 2^{n-1}$, $\dim \mathfrak{so}(n) = n(n-1)/2$, $\dim \mathfrak{cso}(n) = n(n-1)/2 + 1$, and contact superconformal family distinction between $\mathcal K(n)$ ($n > 4$) and the codimension-$1$ derived algebra $\mathcal K'(1,4)$ ($n=4$).
- **Artifacts:**
  - Exact Grassmann superalgebra & contact-operator verifier: [verify_contact_superconformal_tensor_modules.py](./verify_contact_superconformal_tensor_modules.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [ContactSuperconformalTensorModules.lean](./lean/ContactSuperconformalTensorModules.lean)
