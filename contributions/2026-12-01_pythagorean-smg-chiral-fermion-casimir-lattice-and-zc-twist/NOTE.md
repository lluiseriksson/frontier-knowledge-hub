# Universal Primitive Pythagorean `(a, b, c, 0)` SMG Casimir Junction: Orthogonal Bosonization, Brahmagupta–Fibonacci Charge Lattice, Unique Even $\sqrt{-1} \pmod c$ Mutual $\mathbb{Z}_c$ Soliton-String Twist, & Unlike-Gapped DD/DN Decoupling

- **Target preprint:** C. W. J. Beenakker, *Casimir effect of symmetrically gapped chiral fermions*, `arXiv:2611.37715` (November 2026).
- **Author of this note & verification package:** Lluis Eriksson (`editor@airr.science`).
- **License:** CC-BY-4.0 (this note); MIT (Python verifier & Lean 4.36.0 kernel).

---

## 1. Motivation & Honest Scope

Beenakker (`arXiv:2611.37715`) derives the Casimir force between two symmetrically gapped (SMG) interfaces in the 1D anomaly-free charge `(3, 4, 5, 0)` chiral-fermion model of Wang and Wen via two decoupled sine-Gordon Luttinger liquids ($d = 5K$, Luther–Emery SNS mapping at $K = 1/5$ with $v_F = 5 v_0 / 13$), identifies the long-junction charging lattice $\Lambda = \{(Q, Q') \in \mathbb{Z}^2 : 3Q + 4Q' \equiv 0 \pmod 5\}$ with $(Q = 1, Q = 2)$ minimal-energy degeneracy $E_\phi / E_W = 5$, derives the mutual $\mathbb{Z}_5$ soliton-string twist $J_1 \in N_1 - \frac{2}{5} N_2 + 2\mathbb{Z}$, $J_2 \in N_2 + \frac{2}{5} N_1 + 2\mathbb{Z}$ together with four local 3-fermion composites (`Appendix B`, Eqs. (564)–(585)), and highlights in `Section VI` (*Conclusion*, line 425) the open direction of an unlike-gapped (Majorana-binding) junction where one bosonic field switches to Dirichlet–Neumann boundary conditions and shifts the phase-independent Casimir energy from $-\pi\hbar v / (12L)$ to $-\pi\hbar v / (48L)$.

**What this note proves & verifies (exact, constructive, zero-float):**
1. **Universal Primitive Pythagorean `(a, b, c, 0)` Bosonization & Decoupling:** For **every** primitive Pythagorean triple $(a, b, c) = (p^2 - q^2, 2pq, p^2 + q^2)$ with integers $p > q \ge 1$, $\gcd(p, q) = 1$, and $p + q$ odd (Beenakker's `(3, 4, 5, 0)` model is $(p, q) = (2, 1)$), the $4 \times 4$ integer bosonization matrix
   $$O_{p,q} = \begin{pmatrix} q & -p & q & p \\ p & q & -p & q \\ q & -p & -q & -p \\ p & q & p & -q \end{pmatrix}$$
   satisfies $O_{p,q} O_{p,q}^\top = 2c I_4$, annihilates the $\mathrm{U}(1)$ charge vector $(a, b, c, 0)$ in both neutral rows $(\phi_1, \phi_2)$, satisfies the exact Lorentzian null-lattice conditions $\ell_i^\top \operatorname{diag}(1,1,-1,-1) \ell_j = 0$, and decouples $H_{abc0}$ into two independent sine-Gordon Luttinger liquids with scaling dimension $d = c K$, gapped range $K \in (0, 2/c)$, Luther–Emery SNS point $K_* = 1/c$, and renormalized Fermi velocity $v_F = \frac{2c}{c^2 + 1} v_0$ (recovering $5 v_0 / 13$ at $c = 5$).
2. **Exact Brahmagupta–Fibonacci Charge Lattice $\Lambda_c$, Parity, Surjectivity, & Universal $(q, p)$-Degeneracy:** With soliton numbers $N_1 = q n_a - p n_b - q n_c - p n_0$, $N_2 = p n_a + q n_b + p n_c - q n_0$:
   $$Q = -q N_1 + p N_2 = a n_a + b n_b + c n_c, \qquad Q' = p N_1 + q N_2 = b n_a - a n_b - c n_0,$$
   $$Q^2 + Q'^2 = c(N_1^2 + N_2^2), \qquad a Q + b Q' = c(q N_1 + p N_2) \equiv 0 \pmod c,$$
   with long-junction charging energy $E_\phi = E_W (Q^2 + Q'^2)$ where $E_W = \frac{\pi\hbar v}{2 c^2 L K}$. The map $(N_1, N_2) \mapsto (Q, Q')$ is a bijection onto $\Lambda_c = \{(Q, Q') \in \mathbb{Z}^2 : c \mid (a Q + b Q')\}$, fermion parity matches identically ($N_1 + N_2 \equiv n_a + n_b + n_c + n_0 \pmod 2$) because $p + q$ is odd, $\mathbb{Z}^4 \twoheadrightarrow \mathbb{Z}^2$ is surjective, and the minimal nonzero charging energy $E_{\min}(Q) / E_W = c$ is attained at **both** $Q = q$ (via $(q, -p)$) and $Q = p$ (via $(p, q)$) — generalizing Beenakker's `(Q=1, Q=2)` degeneracy universally.
3. **Unique Even $\sqrt{-1} \pmod c$ Mutual $\mathbb{Z}_c$ Twist & Exact Local Composite Factorization:** For every primitive Pythagorean $(p, q)$, there exists a **unique** even integer $k \in (-c, c)$ satisfying $k p \equiv q \pmod c$, $k q \equiv -p \pmod c$, and hence $k^2 \equiv -1 \pmod c$ (with explicit closed forms $k = -2m^2$ for $(p, q) = (m+1, m)$ and $k = -2m$ for $(p, q) = (2m, 1)$). Writing $c J_1 = q n_a - p n_b + q n_c + p n_0$ and $c J_2 = p n_a + q n_b - p n_c + q n_0$, every occupation vector obeys
   $$J_1 \in N_1 + \frac{k}{c} N_2 + 2\mathbb{Z}, \qquad J_2 \in N_2 - \frac{k}{c} N_1 + 2\mathbb{Z},$$
   so the chiral-fermion and two-Dirac state spaces coincide iff $c \mid N_1$ and $c \mid N_2$ (in particular in the vacuum sector $N_1 = N_2 = 0$, extending ${\cal E}_{abc0}|_{K=1/c} = \frac{1}{2}\sum_{j=1}^2 {\cal E}_{\mathrm{SNS}}(\delta_j)$ to the entire primitive Pythagorean family). Moreover, with string fields $W_j(x) = \exp\!\bigl(\frac{-i k}{\sqrt{c}} \phi_j(x)\bigr)$, the four vertex operators $\psi_{R1} W_2, \psi_{L1} W_2, \psi_{R2} W_1^\dagger, \psi_{L2} W_1^\dagger$ have **exact integer** fermion-exponent vectors $r_1, l_1, r_2, l_2 \in \mathbb{Z}^4$, satisfying $r_j - l_j = \ell_j$ (exact string cancellation in mass bilinears), exact universal Lorentzian conformal spin $s = \pm \frac{1}{2}$ (an algebraic identity independent of $k$), and exact odd free scaling parameter $2\Delta_{\mathrm{free}} = \frac{c^2 + 1 + k^2}{2c}$ (guaranteeing odd fermion parity for all four composites).
4. **Universal Unlike-Gapped (Majorana-Binding) Junction Decoupling (`Section VI`):** Flipping $\varphi_0 \mapsto -\varphi_0$ gives the second inequivalent $\mathrm{U}(1)$-neutral Lorentzian-null gapping lattice $\tilde{\ell}_1 = (q, -p, q, -p), \tilde{\ell}_2 = (p, q, -p, -q)$. Under the $O(2)$ flavour-plane rotation $\frac{1}{\sqrt{c}}\begin{pmatrix} q & -p \\ p & q \end{pmatrix}$ (which preserves the isotropic Luttinger kinetic term $K_1 = K_2 = K, v_1 = v_2 = v$), $\Phi_+ = \frac{q\phi_1 - p\phi_2}{\sqrt{c}} = \frac{-a\varphi_a - b\varphi_b + c\varphi_c}{2c}$ is pinned identically on both sides (Dirichlet–Dirichlet), whereas $\Phi_- = \frac{p\phi_1 + q\phi_2}{\sqrt{c}} = \frac{b\varphi_a - a\varphi_b + c\varphi_0}{2c}$ meets its exact canonical dual $\Theta_- = \frac{p\theta_1 + q\theta_2}{\sqrt{c}} = \tilde{\Phi}_-$ on the right (Dirichlet–Neumann). This proves the universal $4\times$ long-junction Casimir reduction $-\frac{\pi\hbar v}{12L} \to -\frac{\pi\hbar v}{48L}$ for every $(p, q)$ and pinpoints the exact bulk-cosine coupling obstruction ($p, q \neq 0$) preventing a decoupled Luther–Emery mapping across an unlike-gapped interface.

**Scope boundary:** All results in this package verify the exact algebraic, lattice, bosonization, refermionization-sector, vertex-operator, and boundary-condition structures over $\mathbb{Z}$ and $\mathbb{Q}$. Non-perturbative sine-Gordon TBA / continuum path-integral derivations (e.g. Zamolodchikov's mass–coupling formula and analytic continuation of the SNS integral at $K = 1/c$) remain in Beenakker (`arXiv:2611.37715`) and references therein.

---

## 2. Verification Summary

- **Zero-float pure-stdlib Python verifier:** `src/verify_pythagorean_smg_casimir.py`
  - AST audit: `float_consts=0 float_calls=0 banned_imports=0`.
  - Exhaustively verifies all 4 theorem families across all `131` primitive Pythagorean pairs with $p \le 25$ (up to $c = 1201$), including exact reproduction of Beenakker's `(3, 4, 5, 0)` velocities (`5/13`), minimal charging spectrum `[0, 5, 5, 10, 20, 25]`, and Appendix B local composites `(1,-1,0,1), (0,1,-1,-1), (1,1,-1,0), (-1,0,1,-1)`.
  - Run command: `python -W error src/verify_pythagorean_smg_casimir.py`
  - Deterministic digest: `SHA256-16: 15d55e50abfbe853` (`OVERALL: ALL PASS`).
- **Lean 4.36.0 formalization (zero Mathlib, zero `sorry`, zero `Classical.choice`):** `lean/PythagoreanSmgCasimir.lean`
  - `orthogonal_bosonization_and_neutrality` (universal over all `p q : Int`)
  - `brahmagupta_charge_lattice_and_degeneracy` (universal over all `p q na nb nc n0 : Int`)
  - `fermion_parity_match` (universal over all `p q na nb nc n0 : Int` with `(p + q) % 2 = 1`)
  - `universal_zc_mutual_twist` (universal over all `p q m na nb nc n0 : Int`)
  - `local_composite_spin_and_dimension_identity` (universal over all `p q k : Int`)
  - `unlike_gapped_dd_dn_decoupling` (universal over all `p q : Int`)
  - `finite_pythagorean_smg_certificate` (axiom-free finite kernel certificate for the first 6 primitive Pythagorean models + Beenakker's exact 3-4-5-0 composites and charging spectrum)
  - Compile command: `lean -DwarningAsError=true lean/PythagoreanSmgCasimir.lean`.
