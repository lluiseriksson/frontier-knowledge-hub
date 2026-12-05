# Cycle #503 — Failure of Uniform Interpolation in Intuitionistic Epistemic Logic $\mathrm{IEL}$ (`arXiv:2611.38896`)

- **Paper:** *The Failure of the Uniform Interpolation Property of Intuitionistic Epistemic Logic $\mathrm{IEL}$* (`arXiv:2611.38896`)
- **Author:** Xin Li (Tsinghua–UvA JRC for Logic)
- **Target Theorems & Proofs Verified:**
  1. **Hilbert-style Finite Approximations (`lem:box-iteration`, `lem:4-1`):**
     For $F(p,q,r) \equiv ((q \to p) \land (\Box p \to p)) \land (p \to r)$, every $n \ge 0$ satisfies $\vdash_{\mathrm{IEL}^{-}} F \to (\Box^n q \to r)$ and $\vdash_{\mathrm{IEL}^{-}} ((\Box^n q \to r) \to r) \to (F \to r)$, with monotonic chain $\Box^i q \to \Box^j q$ ($i \le j$).
  2. **Syntactic Finite Approximation Theorem in Krupski–Yatmanov sequent calculus $\mathsf G$ (`thm:3-3`, `thm:4-2`, `cor:4-3`):**
     For any finite multiset $\Omega \subseteq \{q \to p, \Box p \to p, p \to r\}$ and $p$-free $\Gamma, \alpha$, derivability of $\Omega, \Gamma \Rightarrow \alpha$ yields $(\Box^n q \to r), \Gamma \Rightarrow \alpha$ for some finite $n \ge 0$ (proved via simultaneous induction over $(\mathrm{P}_0, \mathrm{P}_1, \mathrm{P}_2)$ with $\mathrm{Elim}_p$ and $\mathrm{Lift}_{L,0,1}$).
  3. **Non-derivability & Strict Separation (`lem:5-1`, `lem:5-2`, `cor:strict-box-iteration`, `lem:6-1`, `lem:6-2`):**
     - `lem:5-1`: For any finite multiset $\Delta$ of formulas $\Box^i q$ ($i \ge 0$) and any $k \ge 0$, $\mathsf G \nvdash \Delta \Rightarrow \Box^k \bot$.
     - `lem:5-2`: For any $j \ge 0$ and $\Delta$ of formulas $\Box^i q$ with all $i > j$, $\mathsf G \nvdash \Delta \Rightarrow \Box^j q$; hence $\nvdash_{\mathrm{IEL}} \Box^m q \to \Box^n q$ ($m > n$).
     - Consequently $\Box^n q \to r$ becomes strictly stronger and $(\Box^n q \to r) \to r$ becomes strictly weaker in every $L \in [\mathrm{IEL}^{-}, \mathrm{IEL}]$.
  4. **Failure of both Post- and Pre-Uniform Interpolation (`thm:7-1`, `cor:7-2`):**
     Neither $F$ (no uniform post-interpolant in $p$) nor $F \to r$ (no uniform pre-interpolant in $p$) admits a uniform interpolant in any $\mathrm{IEL}^{-} \subseteq L \subseteq \mathrm{IEL}$.

## Verification Artifacts
- Pure-stdlib finite Heyting–IEL Kripke countermodel & proof-search verifier: [verify_iel_uniform_interpolation.py](verify_iel_uniform_interpolation.py)
- Zero-axiom Lean 4.36.0 formalization of sequent calculus $\mathsf G$, `lem:5-1`, `lem:5-2`, and fixed-point non-stabilization (`20` theorems): [IelUniformInterpolation.lean](IelUniformInterpolation.lean)
