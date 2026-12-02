# Fixed-Point Sublattices of the Niemeier Lattice $N(A_1^{24})$ under $M_{24}$: Exact Gram-Matrix, Lattice-Enumeration, and Cusp-Order Certification of $\Theta_{N(A_1^{24}), g} = \Theta_{\mathrm{Leech}, g} + 2\chi_g \eta_g$

## Original Author Attribution & Provenance

- **Source paper:** Titus Pavlovic (University of Cologne), *"On some sublattices of the Niemeier lattice with root system $A_1^{24}$ and their Theta functions"*, [arXiv:2612.01912](https://arxiv.org/abs/2612.01912) (2026).
- **Original author's core contributions (strictly credited to Titus Pavlovic):**
  - Explicit construction of the fixed-point sublattices $L^{N(A_1^{24}), g}$ and their Gram matrices $A^{N(A_1^{24}), g}$ for every conjugacy class $[g]$ of the largest Mathieu group $M_{24}$ (Section 2, Proposition `345`).
  - Proof of Theorem `toto` (suggested by John F. R. Duncan): $\Theta_{N(A_1^{24}), g}(\tau) = \Theta_{\mathrm{Leech}, g}(\tau) + 2\chi_g \eta_g(\tau)$ for all $g \in M_{24}$, giving the representation-number identity $2\chi_g c_g(m) = a_g(m) - b_g(m)$ for the Fourier coefficients of the Dedekind $\eta$-product $\eta_g$.

## Our Formally Verified Algebraic Core & Direct Enumeration Audits (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal Lattice-Parity, Evenness & Root-Count Proofs (`NiemeierA124M24ThetaIdentities.lean`):**
   - `all_even_cycles_force_even_sum`: universal Lean proof of Lemma `lemeleme` — whenever all cycle lengths $n_j$ are even, $\sum_j n_j z_j \equiv 0 \pmod 2$, collapsing $L^{\mathrm{Leech}, g}$ identically to $L^{N(A_1^{24}), g}$.
   - `golay_lattice_universal_evenness`: universal proof that doubly-even Golay codewords ($w(c) \equiv 0 \pmod 4$) force $\|c + 2z\|^2 \equiv 0 \pmod 4$, making $N(A_1^{24})$ and all its fixed-point sublattices even integral.
   - `leech_sector1_rootless_bound` & `niemeier_root_cycle_characterization`: universal proofs that Sector-1 Leech vectors satisfy $\sum n_j y_j^2 \ge 24 > 16$ ($\|x\|^2 \ge 3 > 2$, rootless), while zero-codeword vectors of $L^{N(A_1^{24}), g}$ have $\|x\|^2 = 2$ iff supported on a single 1-cycle with $z = \pm 1$ (giving exactly $2\chi_g$ roots).
2. **Independent Exact-$\mathbb{Q}$ Lattice & Modular Audits (`verify_niemeier_a124_m24_theta_identities.py`):**
   - Reconstructed all 6 explicit Section 2 Gram matrices (`21AB`, `3B`, `23AB`, `15AB`, `14AB`, `11A`) directly from their 24-dimensional basis vectors, certifying symmetry, evenness, strict positive definiteness via Sylvester leading principal minors, exact determinants ($\prod n_j$: `63, 6561, 23, 225, 196, 121`), and exact minimal levels (`21, 3, 23, 15, 14, 11`).
   - Certified Theorem `toto` ($\Theta_{N(A_1^{24}), g} = \Theta_{\mathrm{Leech}, g} + 2\chi_g \eta_g$) through $q^{10}$ by **direct integer vector enumeration** of both $L^{N(A_1^{24}), g}$ and $L^{\mathrm{Leech}, g}$ on `21AB`, `23AB`, `15AB`, `14AB`, and `11A`, plus exact verification of all Table 3 cusp vanishing orders across all 11 $\chi_g > 0$ classes with nontrivial cusps.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_niemeier_a124_m24_theta_identities.py`](src/verify_niemeier_a124_m24_theta_identities.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: ac38c9108e1de245`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/NiemeierA124M24ThetaIdentities.lean`](lean/NiemeierA124M24ThetaIdentities.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
