# Cycle #485: arXiv:2602.19602 — Axiomatizations of Presburger Arithmetic With Predicates For Powers

- **Paper:** *Axiomatizations of Presburger Arithmetic With Predicates For Powers* (Philipp Hieronymi, Michael Reitmeir, Xiaoduo Wang; `arXiv:2602.19602`, `math.LO`).
- **Lean 4.36.0 (`PresburgerPowersAxioms.lean`):** 20 constructive theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`) formalizing:
  - Multiplicative dependence definability (`prelims.tex`, `thm:dependence`): `k^r = 1 ↔ r = 0` (`k ≥ 2`), constructive divisibility `(k^m - 1) ∣ (k^(m*t) - 1)` for all `t`, and exact non-divisibility for `0 < r < m`.
  - Basic Inequality axioms (`axioms.tex:193-209`): direct proof of the paper's example `2^a < 2^b < 4 * 2^a → b = a + 1` and `(2^a % 3, 2^b % 3) ∈ {(1,2), (2,1)}`, plus Archimedean orbit bracket uniqueness (`ordered.tex:66-71`, `prop:rep-per-arch-class`).
  - Carmichael congruence axioms (`axioms.tex:139-185`, `lem:carmichael-use`): constructive period invariance `a^(q*e+r) % m = a^r % m`, odd-square law `λ(8) = 2`, and the mixed-factor orbit identity `2^(t+6) % 60 = 2^(t+2) % 60` (`μ = 2`, `λ(15) = 4`).
  - Complete unconditional Mann/S-unit equation solutions (`axioms.tex:53-133`): full classification of `3^b - 2^a = 1` (`(1,1), (3,2)`, obstructed at `a ≥ 4` by `mod 16 → 5 ∣ 2^a`) and `2^a - 3^b = 1` (`(1,0), (2,1)`, obstructed at `b ≥ 2` by `mod 9 → 7 ∣ 3^b`), plus integer cancellation (`small.tex`, `thm:at-most-one`) and exact integer $\log_2(3)$ convergent brackets (`ordered.tex`, `thm:kronecker-dense`).
- **Exact Zero-Float Python Verifier (`verify_presburger_powers_axioms.py`):**
  - Checked all `2 ≤ k, ℓ ≤ 64` multiplicative dependence pairs via exact prime factorization and verified `(k^m - 1) ∣ (k^r - 1) ⇔ m ∣ r` for all dependent pairs up to `r ≤ 4m`.
  - Computed exact Carmichael values `λ(n)` across `n = 1..60` and verified preperiod `μ` + periodic cycle `λ(d_2)` + omitted residue exclusion sets `E` for bases `ℓ ∈ {2,3,5,6,7,10}`.
  - Exhausted primitive non-degenerate `{2,3}`-unit sums `x_1 + x_2 = x_3` (`a,b ≤ 12`), bounded `2^a + 3^b = 5^c` (`a,b,c ≤ 30`), proved `|2^a - 3^b| = 1` completeness, verified `2^a < 2^b < 4*2^a`, checked `{2,3,5}` inequality windows, and verified exact integer $\log_2(3)$ Diophantine brackets up to `(84, 53)` with zero floats.
- **Caught TeX Errata in `arXiv:2602.19602`:**
  1. `ordered.tex:118` (`Eq. (3)`): `\frac{h_j^+(u_{2:m}, v_{2:n})}{y_2}` writes `y_2` instead of `v_2`.
  2. `axioms.tex:144` (`def:carmichael-axioms`): `\lambda(n) := \lcm(\lambda(p_1^{v_1}) \cdots \lambda(p_m^{v_m}))` writes product `\cdots` instead of comma-separated arguments (plus stray `.,` at `axioms.tex:143`).
  3. `orderless.tex:28`: `\Delta` is described as a finite subset of `d_{\mathcal{M}}(g)` instead of `d_{\mathcal{M}}(\alpha)`.
