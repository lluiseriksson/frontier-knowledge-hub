# Ran Azouri (arXiv:2511.07668) — Motivic Nearby Cycles and Their Monodromy at a Singular Point

- **Source:** [arXiv:2511.07668](https://arxiv.org/abs/2511.07668) (`Ran_Azouri_-_PCMI_talk_arxiv.tex`)
- **Author:** Ran Azouri
- **Domain:** Motivic Homotopy Theory, Quadratic Invariants & Singularity Theory

## Core Results

1. **Quadratic Refinement of Deligne–Milnor (`th:Az`, `th:LPLS`):**
   Using Ayoub's motivic nearby cycles functor $\Psi_f: \mathrm{SH}(X_\eta) \to \mathrm{SH}(X_\sigma)$ and explicit weighted/homogeneous semistable reduction $Y_\sigma = D \cup D'$ with smooth stratum $A = D \setminus C$, Azouri computes the quadratic Euler characteristic in $\mathrm{GW}(k)$:
   $$\chi_c(\Psi_f \mathbb{1}|_p) = \chi_c(D) - \langle -1 \rangle \chi_c(A),$$
   recovering and generalizing the Levine–Pepin Lehalleur–Srinivas hypersurface quadratic conductor formula $\Delta \chi(f_F) = \langle r \rangle - \langle 1 \rangle + (-\langle r \rangle)^n \mu^q_{f_F, o} \in \mathrm{GW}(k)$ in terms of the Eisenbud–Khimshiashvili–Levine local Jacobian bilinear form $\mu^q_{f, p}$.
2. **Motivic Monodromy & Picard–Lefschetz Enhancement:**
   Computing $\Psi_f \mathbb{1}$ on weighted homogeneous isolated singularities via the localization triangle $(C \xrightarrow{i} D \xleftarrow{j} A)$ yields the motivic monodromy endomorphism $N$ inside Voevodsky rational motives $\mathrm{DM}_{\mathbb{Q}}$, refining the classical Picard–Lefschetz formula.

## Verification Summary

- `verify_azouri_motivic_nearby_cycles_monodromy.py`: Exact integer/rational (`Fraction`) verification of the Brieskorn–Pham Jacobian ring quadratic form $[B_{f,p}]$ in $\mathrm{GW}(\mathbb{Q})$ (`(rank, signature)` invariants), verification of the Levine–Pepin Lehalleur–Srinivas quadratic conductor formula $\Delta \chi(f_F) = \langle r \rangle - \langle 1 \rangle + (-\langle r \rangle)^n \mu^q$ under specialization $\mathrm{rk}: \mathrm{GW} \to \mathbb{Z}$ (`(-1)^n mu`), Milnor–Orlik quasi-homogeneous Milnor numbers $\mu = \prod (r/a_i - 1)$, and hyperbolic cancellation $\langle -1 \rangle (\langle a \rangle + \langle -a \rangle) = \langle a \rangle + \langle -a \rangle$.
- `AzouriMotivicNearbyCyclesMonodromy.lean`: 20 Lean 4.36.0 theorems formalizing Milnor–Orlik rank formulas, Jacobian ring products, Grothendieck–Witt hyperbolic rank parity, and semistable stratum decompositions (zero bad axioms, zero `omega`).
