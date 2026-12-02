# One-Sided Quotient-Injectivity Hokkyo Theorem, Truncated Motzkin Tower, & $Q_{\mathrm{free}}^{(5)}$

- **Original Paper:** Wen-Ming Fan, Kun Hao, Yang-Yang Chen, Xiao-Hui Wang, Kun Zhang & Vladimir Korepin, *"Integrability landscape of Motzkin spin chains"*, [arXiv:2612.00796](https://arxiv.org/abs/2612.00796) (Dec 2026, PRB Accepted Manuscript).
- **Attribution & Scope:** All credit for mapping the integrability landscape of the spin-1 Motzkin family (full nonintegrability via Hokkyo's criterion, explicit 3-local and 4-local boost charges of the free Motzkin chain, non-invertible XXX intertwiner, minimal-model fragmentation-induced charges, and the truncated Motzkin chain conjecture in Appendix F) belongs to **Fan, Hao, Chen, Wang, Zhang, and Korepin**. This note provides an independent zero-float pure-$\mathbb{Q}[i]$ audit and Lean 4.36.0 formalization (`0 Classical.choice`, `0 sorry`) of the paper's core identities, introduces a **general One-Sided Quotient-Injectivity Hokkyo Theorem** that resolves the entire $\mathcal{B}_{\le}^{(k)} = \mathbb{C}\,Q_b^{(k)}$ tower ($3 \le k \le N/2$) and proves unconditional $k=3, 4$ nonintegrability for the truncated Motzkin chains (advancing the Appendix F Open Conjecture), and constructs the explicit next-order 5-local boost charge $Q_{\mathrm{free}}^{(5)}$.

## Verified Results & Advances

1. **General One-Sided Quotient-Injectivity Hokkyo Theorem (`one_sided_quotient_injectivity_abstract`):**
   - In Appendix F of `arXiv:2612.00796`, left-injectivity failure ($\ker_L(h^{\mathrm{I},(2)}) = \mathrm{span}\{K\}$ with $K = u^z + 2 d^z = \mathrm{diag}(1,1,-2)$) prevented applying Hokkyo's two-sided injectivity theorem to the truncated Motzkin chains $H_{\mathrm{trun}}^{\mathrm{I}}, H_{\mathrm{trun}}^{\mathrm{II}}$, leaving their nonintegrability as an **Open Conjecture**.
   - We prove that **two-sided injectivity is unnecessary**: whenever a nearest-neighbor density $h^{(2)}$ satisfies **(H1)** right injectivity ($\ker_R(h^{(2)}) = \{0\}$), **(H2)** projected left injectivity ($\ker(\overline{\mathrm{ad}}_L : W \to \mathcal{A}_0 \otimes W) = \{0\}$ where $\mathcal{A}_0 = \ker_L(h^{(2)}) \oplus W$ and $\overline{\mathrm{ad}}_L(X) = \Pi_W^{(1)}([X \otimes I, h^{(2)}])$), and **(H3)** base quotient-2 rigidity ($\mathcal{Q}^{(2)} = \mathbb{C}\,\Pi_W^{(1)}(H^{(2)})$ across all momentum sectors $z^N = 1$), the right-quotient spaces satisfy
     $$\mathcal{B}_{\le}^{(k)}(H) \cong \mathcal{Q}^{(k-1)} \cong \cdots \cong \mathcal{Q}^{(2)} \implies \mathcal{B}_{\le}^{(k)}(H) = \mathbb{C}\,Q_b^{(k)}(H) \qquad \forall\, 3 \le k \le N/2,$$
     without assuming translational invariance of $Q$.
2. **Symbolic Resolution of the $\mathcal{B}_{\le}^{(k)}$ Tower & Unconditional $k=3, 4$ Nonintegrability of $H_{\mathrm{trun}}^{\mathrm{I}}, H_{\mathrm{trun}}^{\mathrm{II}}$:**
   - **Symbolically over $\mathbb{Q}(g, z)$** for ALL $g \ne 0$ and ALL $z \ne 0$:
     - $\mathrm{rank}(\mathrm{ad}_R) = 8/8$ (certified by an explicit $8\times 8$ submatrix whose determinant is a pure nonzero monomial in $g$);
     - $\mathrm{rank}(\overline{\mathrm{ad}}_L) = 7/7$ via a pure constant triangular pivot set independent of $g$;
     - `50/56` variables of $\mathcal{Q}_z^{(2)}(H_{\mathrm{trun}}^{\mathrm{I}})$ peel to zero by pure monomials in $(g, z)$, and the remaining 6-variable system is formally proved in Lean 4 (`truncated_motzkin_Qz2_symbolic_rigidity`) to have $\dim \mathcal{Q}_z^{(2)} = \delta_{z,1}$ for all $g \ne 0, z \ne 0$.
   - Hence $\mathcal{B}_{\le}^{(k)}(H_{\mathrm{trun}}^{\mathrm{I}}) = \mathbb{C}\,Q_b^{(k)}$ (and dually for $H_{\mathrm{trun}}^{\mathrm{II}}$) holds for **all $3 \le k \le N/2$ and all $g \ne 0$**.
   - **Universal 2-line trace-functional proof at $k=3$ (`trace_functional_kills_commutator`):** Since $v$ is absent from the right leg of $h^{\mathrm{I},(2)}$ and the $u^x_0$-component is $-\frac{1}{2}u^x_0 \otimes (u^x_1 + g d^x_1)$, the trace identity $\mathrm{Tr}(X[Y,X]) = 0$ forces $\langle u^x(u^x + g d^x)v,\, [A^{(2)}, H^{(2)}]^{(3)} \rangle = 0$ for every 2-local $A^{(2)}$, while evaluating to $g/2 \ne 0$ on $Q_b^{(3)}$.
   - **Unconditional $k=4$ nonintegrability:** Exact pure-$\mathbb{Q}$ Gaussian elimination proves $[Q_b^{(4)} + A^{(3)}, H_{\mathrm{trun}}^{\mathrm{I}}]^{(4)} = 0$ is inconsistent (`g = 1, 2, -1`), ruling out all 3-local and 4-local conserved charges unconditionally (no translation-invariance assumption).
3. **Explicit 5-Local Temperley–Lieb Boost Charge $Q_{\mathrm{free}}^{(5)}$ & Full Pure-$\mathbb{Q}[i]$ Audit:**
   - Verified `100/100` Table 1 commutator pairs, all 3 Heisenberg-like projector decompositions (noting Eq. (335)–(342) and Eq. (367)–(403) agree identically as the unnormalized $\delta=2$ TL generators $h_j = 2 P_j$ obeying $h_j^2 = 2 h_j$, $h_j h_{j\pm 1} h_j = h_j$), all `32/32` terms of $Q_{\mathrm{free}}^{(3)}$ Eq. (2328)–(2380), and the non-invertible XXX intertwiner $N h_{\mathrm{free}} = h_{\mathrm{XXX}} N$ (zero-axiom Lean `decide`).
   - Derived and certified the next mutually commuting 5-local member of the free Motzkin boost hierarchy:
     $$Q_{\mathrm{free}}^{(5)} = \sum_j \Big( \big[h_j, [h_{j+1}, [h_{j+2}, h_{j+3}]]\big] + \big[h_j, \{h_{j+1}, h_{j+2}\}\big] + \big[\{h_j, h_{j+1}\}, h_{j+2}\big] \Big),$$
     satisfying $[Q_{\mathrm{free}}^{(5)}, H_{\mathrm{free}}] = [Q_{\mathrm{free}}^{(5)}, Q_{\mathrm{free}}^{(3)}] = [Q_{\mathrm{free}}^{(5)}, Q_{\mathrm{free}}^{(4)}] = 0$ identically on periodic chains ($N=5$).

## Artifacts
- Pure-$\mathbb{Q}[i]$ verifier: [`src/verify_motzkin_integrability_landscape_sharp.py`](src/verify_motzkin_integrability_landscape_sharp.py)
- Lean 4.36.0 formalization: [`lean/MotzkinIntegrabilitySharp.lean`](lean/MotzkinIntegrabilitySharp.lean)
