# Cycle #394 — arXiv:2612.05797: Lattice Chiral Triality and the Maldacena–Ludwig Boundary Condition in the Fermionic Villain Model

- **Authors:** Tokiro Numasawa, Keita Tsuji, Masataka Watanabe (ISSP / Kavli IPMU / UTokyo)
- **Target:** `arXiv:2612.05797` (`hep-th`) — *Lattice chiral triality and the Maldacena--Ludwig boundary condition in the fermionic Villain model*
- **Contribution Directory:** `contributions/2026-12-04_villain_chiral_triality/`
- **Verifier:** `verify_villain_chiral_triality.py` (pure Python stdlib + `fractions.Fraction`, **zero floats**, exact `4x4` `Spin(8)` Hadamard/reflection matrices `H, H'`, `Z/2Z` & half-integer charge-sector enumeration `(0, v, c, s)`, exact symbolic 8-variable Pythagorean-quotient verification of `Eq. eq:RootTriality`, exact `16x16` Clifford matrix check of `\Gamma \tilde\Gamma` & `-1` Gauss-law Klein factors, and Jacobi `\vartheta_3^4 + \vartheta_2^4` spectrum expansion)
- **Formalization:** `VillainChiralTriality.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Anomaly Cancellation & Spin(8) Hadamard Triality Reflection (`Sec. 2–4`, `Eq. eq:flavor-rotation`):**
   - Verified in exact `Fraction` arithmetic that $H = \frac{1}{2}\left(\begin{smallmatrix}1&1&1&1\\1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1\end{smallmatrix}\right)$ and $H' = I - 2 \mathbf{e}\mathbf{e}^T$ ($\mathbf{e} = \frac{1}{2}(-1,1,1,1)^T$) satisfy $H^2 = I_4 = (H')^2$, $H^T H = I_4$, preserving the zero-mode Euclidean norm $\sum Q_I^2$ identically across all $\mathbb{Z}^4 \cup (\mathbb{Z}+\frac{1}{2})^4$ lattice vectors.
   - Exhaustively verified how $H$ and $H'$ permute the four `SO(8)` affine sectors `(0, v, c, s)` (`c` $\leftrightarrow$ `s` spinor triality exchange vs `v` under $H$, and odd total fermion parity invariance $(-1)^F = \zeta^2 \zeta^3 \zeta^4$).
2. **Exact Symbolic Gross–Neveu = Fidkowski–Kitaev Bosonized Triality (`Eq. eq:RootTriality` line 877):**
   - Verified symbolically modulo $\cos^2\tilde\phi_I + \sin^2\tilde\phi_I = 1$ in exact $\mathbb{Q}[c_1,s_1,\dots,c_4,s_4]$ polynomial arithmetic that
     $$\sum_{1\le I<J\le 4}\cos(2\tilde\phi_I)\cos(2\tilde\phi_J) = \sum_{1\le I<J\le 4}\cos(\Theta_I)\cos(\Theta_J)$$
     identically where $\Theta = 2 H' \tilde\phi$ (`155`-term trigonometric polynomial exact match!).
3. **Auxiliary Majorana Clifford Algebra & Commuting Chiral Parity Dressing (`Sec. 2.2, 3.1`):**
   - Constructed explicit `16 x 16` integer Jordan–Wigner Majorana matrices $\{\psi_I, \tilde\psi_I\}_{I=1..4}$ verifying $\Gamma \tilde\Gamma = \prod_{I=1}^4 (i\tilde\psi_I \psi_I)$ (`+1` ordering phase), Hermitian squares $\Gamma^2 = \tilde\Gamma^2 = I$, Klein sign vector $\epsilon = (-1, +1, +1, +1)$ from $S_j = \psi_j^1 e^{-i\pi \tilde\Gamma_j / 4}$, and $\hat V_j^2 = \prod_I (\mathcal G_j^I)^{-1} \mathcal G_{j+1/2}^I$.
4. **Maldacena–Ludwig Boundary Spectrum & Outgoing Fractional Spinor Charges (`Sec. 6.1–6.2`, `Eq. eq:pat-func-mlml`):**
   - Verified exact $q$-series identity between the zero-mode lattice sum over sectors $0, v, c, s$ (`\sum Q_I^2 / 2`) and $\frac{1}{2}(\vartheta_3(\tau)^4 + \vartheta_2(\tau)^4) + \dots$ up to degree `40`, plus incoming vector unit charge $(1,0,0,0) \xrightarrow{H} (\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, \frac{1}{2})$ preserving $\sum Q_I^2 = 1$.
- **Certificate SHA-256:** `ec11d3042beeeb5ba2c1a4b186344cedbe50b83e1d33b6d17c3418291f4bb7fe` (`OVERALL: ALL PASS`, `PY_EXIT=0`, `LEAN_EXIT=0`, `20/20`, `0 Classical.choice`).
