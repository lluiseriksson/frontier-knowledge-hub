# The Coxeter Transformation as an Automorphism of the Tamarkin-Tsygan Calculus (arXiv:2606.15595)

- **Author:** Marco Armenta (`math.RT`, primary MSC `16E40`, secondary `16E35, 16G20, 16G70`)
- **Paper Note:** Draft `arXiv:2606.15595` explicitly marks `%% VERIFY` audit items (including cospectral tree characteristic polynomials and ranks); our suite independently verifies every matrix, characteristic polynomial, and trace obstruction using exact zero-float $\mathbb{Q}$ arithmetic and Lean 4.36.0.
- **Pure-stdlib zero-float verifier:** [verify_armenta_coxeter_tamarkin_tsygan.py](verify_armenta_coxeter_tamarkin_tsygan.py) — `53/53` exact checks pass (`CERT_SHA256=19af6808c921d7b9d92bd115f960ec4e74229b185f481dd215fcc27bc8c721d3`).
  - Verifies Lemma `lem:coxmatrix` ($\Phi_A = -C_A^{-1} C_A^T$, $\det C_A = \pm 1$, congruence $P C P^T$ and transpose $C^T$ invariance of $\phi_A$).
  - Verifies Example `cor:example` ($\mathbb{D}_4$ vs $\mathbb{A}_4$: $\phi_{\mathbb{D}_4}(x) = (x+1)^2(x^2-x+1) = x^4+x^3+x+1$, $\phi_{\mathbb{A}_4}(x) = x^4+x^3+x^2+x+1$, orders $6$ and $5$, separation $\phi_B - \phi_A = x^2$).
  - Verifies Example `ex:notcomplete` (8-vertex spider $T$ vs double star $T'$: identical Coxeter polynomial $(x+1)^4(x^4-3x^3+x^2-3x+1)$, orientation invariance, $\operatorname{rank}(\Phi + I_8) = 4$, distinct degree sequences).
  - Verifies Example `ex:projspace` & Remark `rem:gldim` (Beilinson algebras $B_1 \dots B_4$ of $\mathbb{P}^n$: $\phi_{B_n}(x) = (x+(-1)^n)^{n+1}$, single Jordan block $(\Phi - (-1)^{n+1} I)^{n+1}=0$, Happel trace obstruction $-\operatorname{tr}(\Phi_{B_2}) = 3 > 1$).
- **Lean 4.36.0 kernel:** [ArmentaCoxeterTamarkinTsygan.lean](lean/ArmentaCoxeterTamarkinTsygan.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
