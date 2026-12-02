# Non-Abelian $A_4$ Vortices in $SO(3)$ Gauge Theory: Exact Binary Tetrahedral $2T$ Class-Fusion Algebra, Fission Chirality Law, $Z(2T)$ Molecule Protection & Commutator-Bridge Classification (`arXiv:2611.41284`)

- **Target paper & author attribution:** Yoshihiko Abe, Tetsutaro Higaki, Kazuya Murakami, Muneto Nitta & Ryo Yokokura, *Fission and molecular binding of non-Abelian $A_4$ vortices in $SO(3)$ gauge theory*, `arXiv:2611.41284v1` (2026-11-30). The $SO(3) \to A_4$ spin-3 gauge–Higgs model, orthonormal harmonic basis `{f_1..f_7}`, gradient-flow discovery of order-2 vortex fission into two opposite-orientation order-3 vortices, and linearly stable finite-separation order-3 vortex molecules are due to Abe, Higaki, Murakami, Nitta & Yokokura.
- **Author of this extension:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave P).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Extensions & Algebraic Selection Laws

1. **Exact Spin-3 Harmonic Basis & Quartic Vacuum Invariant Proof (Theorem 5):**
   Using exact rational spherical monomial integration over $\mathbb{Q}$, we certify harmonicity ($\Delta f_A = 0$) and exact orthonormality ($\langle f_A, f_B\rangle_{\mathbf{7}} = \delta_{AB}$) of all 7 basis polynomials (`eqs. 336–413`), prove $I_2(\phi_{\mathrm{vac}}) = 1$, $I_4(\phi_{\mathrm{vac}}) = \frac{315}{143}$, and $Q(\phi_{\mathrm{vac}}) = \frac{143}{315}I_4 - I_2^2 = 0$ identically on $\phi_{\mathrm{vac}} = \sqrt{105}\,\mathcal{X}\mathcal{Y}\mathcal{Z} = \frac{\sqrt{5}}{3} f_1 + \frac{2}{3} f_6$.

2. **Exact Binary Tetrahedral Group $2T = \pi_1(SO(3)/A_4)$ Class-Fusion Algebra (Theorems 1 & 6):**
   Lifting $A_4 \subset SO(3)$ to the binary tetrahedral group $2T \subset SU(2)$ (24 unit Hurwitz quaternions, 7 conjugacy classes $\{+1\}(1), \{-1\}(1), C_4(6), C_6^+(4), C_6^-(4), C_3^+(4), C_3^-(4)$), we compute the exact integer class-algebra fusion rules of $\mathbb{Z}[2T]$:
   $$C_6^+ \cdot C_6^- = 4\{+1\} + 2 C_4, \qquad C_6^+ \cdot C_6^+ = 3 C_6^- + 1 C_3^+, \qquad C_6^- \cdot C_6^- = 3 C_6^+ + 1 C_3^-, \qquad C_4 \cdot C_4 = 6\{+1\} + 6\{-1\} + 4 C_4.$$

3. **Fission Chirality Law & $Z(2T)$ Molecule Protection Theorem (Theorems 2 & 3):**
   - **Fission Chirality Law:** For any two unit sign triples $s, t \in \{\pm 1\}^3$ of equal chirality ($s_1 s_2 s_3 = t_1 t_2 t_3$), $s \cdot t \in \{3, -1\}$ (never $+1$), hence $\mathrm{Re}(q_1 q_2) = (1 - s\cdot t)/4 \neq 0$. Thus $C_6^+ \cdot C_6^+$ and $C_6^- \cdot C_6^-$ contain **zero** elements of $C_4$, proving algebraically why an order-2 vortex ($C_4$) can **only** fission into opposite-chirality order-3 vortices ($C_6^+ + C_6^-$).
   - **$Z(2T)$ Molecule Protection:** Every co-axial square of $q \in C_6^+$ satisfies $q^2 = -q^{-1} \in C_3^+ = -C_6^-$. Although $q^2$ and $q^{-1}$ project to the **same** $A_4$ holonomy ($r_3^2 = r_3^{-1}$), they differ by the non-contractible central $2\pi$-rotation $-1 \in Z(2T)$, topologically forbidding Abe et al.'s doubly-wound $2\times C_6^+$ vortex molecule from decaying into a single $C_6^-$ vortex!

4. **Complete 576-Pair Commutator-Bridge Classification in $2T$ (Theorems 4 & 7):**
   Since $[2T, 2T] = Q_8$, crossing vortices obey exact bridge-formation rules:
   - Orthogonal-axis $C_4 \times C_4$ pairs (`24/36`) carry a **pure $SO(3)$ $2\pi$-string bridge** $[i, j] = -1 \in Z(2T)$ (invisible in $A_4 = 2T/\{\pm 1\}$);
   - All `12` opposite-chirality fission pairs ($q_1 q_2 \in C_4$) carry a $C_4$ bridge;
   - All `4` co-axial $C_6^+ \times C_6^+$ molecule pairs commute ($[q, q] = +1$, zero bridge obstruction).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** `src/verify_a4_vortex_binary_tetrahedral_sharp.py` (`python -W error`, AST `0/0/0`, `0.18s`, `SHA256-16: 5eebded78641a7af`).
- **Lean 4.36.0 formalization:** `lean/A4VortexBinaryTetrahedralSharp.lean` (`lean -DwarningAsError=true`, `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free).
