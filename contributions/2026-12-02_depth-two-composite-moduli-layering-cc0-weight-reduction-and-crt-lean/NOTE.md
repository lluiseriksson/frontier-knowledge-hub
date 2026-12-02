# Depth-Two Lower Bounds for Inner Product & Kronecker Powers (`arXiv:2612.00720`): Constructive Lean 4 Formalization of Circuit Layering (`lin:lem-layer`), `CC^0` Weight Reduction (`M:cor-cc0`) & Composite-Modulus CRT Cert

- **Original Paper:** Tejasvi Singh Tomar, *"Depth-two lower bounds for inner product and Kronecker powers: composite moduli, threshold gates, and linear circuits"*, [arXiv:2612.00720](https://arxiv.org/abs/2612.00720) (2026).
- **Attribution & Scope:** The unconditional $2^{\Omega(k)}$ lower bounds for composite-modulus $\mathsf{MOD}_m \circ \mathcal{SYM}_w$ circuits computing $\mathsf{MIP}_q$ ($\gcd(m, q) = 1$, Theorem `M:thm`, Corollary `M:cor-cc0`), the depth-$d$ circuit layering lemma (`lin:lem-layer`), and the Kronecker-power rectangle price bound (`lin:bb-rect`) are due to Tejasvi Singh Tomar (`arXiv:2612.00720`). Our contribution is a constructive, zero-`Classical.choice` Lean 4.36.0 formalization of `lin:lem-layer`, `M:cor-cc0`'s modular weight-reduction step, the rectangle-price squared identity, and a zero-axiom composite-modulus CRT bijection certificate, paired with a zero-float Python verification implementing the layering transform on concrete depth-2/3/4 linear circuits and auditing `1,024` modular-reduction cases and `8` composite moduli.

## Verified Results

1. **Depth-$d$ Circuit Layering & Depth-2 Decomposition Bounds (`lin:lem-layer` — `lin_lem_layer_wire_bounds`):**
   Constructively proves over arbitrary wire lists that subdividing each wire $(u, v)$ into $\ell(v) - \ell(u) \le d$ layered wires produces $\le d s$ wires, and routing each of the $\mathrm{nnz}(Z)$ direct wires of a depth-2 decomposition $D$ through a layer-1 node produces $\mathrm{size}(D) + \mathrm{nnz}(Z) \le 2\,\mathrm{size}(D)$ wires. Verified with exact matrix equality on concrete depth-2, depth-3, and depth-4 circuits in pure-`ℤ` Python.
2. **Depth-Two $\mathsf{CC}^0$ Weight Reduction (`M:cor-cc0` — `cor_cc0_mod_weight_reduction`):**
   Constructively proves over arbitrary integer weight/input lists that replacing each $u_i$ with $u_i \bmod m' \in \{0, \dots, m'-1\}$ preserves $(\sum u_i x_i) \bmod m'$ identically (`2(m'-1) + 1 = 2 m' - 1`), audited across `1,024` input pairs in Python.
3. **Rectangle Price Bound Algebra (`lin:bb-rect` — `lin_bb_rect_price_squared_identity`):**
   Constructively proves $L \le R$, $W \le R$, and $(L + R)^2 = 2 L^2 + W^2 + 2 L R$ for all $L, W, R \ge 0$ with $R^2 = L^2 + W^2$.
4. **Zero-Axiom Composite-Modulus CRT Certificate (`composite_mod_crt_and_D_param_cert`):**
   Kernel-verified (`does not depend on any axioms`) exact CRT bijections $\mathbb{Z}_6 \simeq \mathbb{Z}_2 \times \mathbb{Z}_3$ and $\mathbb{Z}_{30} \simeq \mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_5$, coprimality $\gcd(6,5)=\gcd(30,7)=1$, and $D(6)=2, D(12)=3, D(30)=4$ (extended to `8` composite moduli up to `m = 60` in Python).

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_depth2_composite_moduli.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `1` axiom-free, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/DepthTwoCompositeModuli.lean
  ```
