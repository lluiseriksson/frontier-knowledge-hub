# Higher Orbital Integrals on Motion Groups and Mackey Deformation (`arXiv:2507.21008`, Cycle #1077)

- **Paper:** *Higher orbital integrals on motion groups and Mackey deformation*, Angel Román, Yanli Song, and Xiang Tang (`arXiv:2507.21008`).
- **Core Results:**
  1. **Motion-Group Cyclic Cocycles (Def. 3):** Defines explicit degree-$n$ higher orbital integrals $\tau_{A,x}(f_0,\dots,f_n)$ on Schwartz algebras of Cartan motion groups $G_0 = K \ltimes \mathfrak{p}$ via alternating $S_n$ sums over $A$-projections.
  2. **Mackey Deformation Convergence (Thm. 1):** For a regular element $x \in T \subset M_t$ along Connes' tangent/deformation groupoid $\mathbb{G} = \{G_t\}$, proves
     $$\lim_{t \to 0} \Phi_{P_t, x, t}(f_{0,t}, \dots, f_{n,t}) = \det\nolimits_{\mathfrak{p}}(\mathrm{Ad}_x - \mathrm{Id})^{-1} J_\phi^{-1} \tau_{\mathfrak{a}, x}(f_{0,0}, \dots, f_{n,0}),$$
     with $J_\phi = 2^{-\frac{\dim N}{2}}$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_roman_song_tang_higher_orbital_integrals.py`) + 20-theorem constructive Lean 4.36.0 proof (`RomanSongTangHigherOrbitalIntegrals.lean`, `0 Classical.choice`, `0 sorry`).
