# Primes in Arithmetic Progressions Between Consecutive Cubes: Constructive Lean 4 Cube-Gap Mod-6 Congruence, Trapezoidal Smoothing Kernel Symmetry & Reduced Residue Necessity

- **Original Paper:** Adrian Dudek & Ethan Simpson Lee, [arXiv:2612.01218](https://arxiv.org/abs/2612.01218)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dbf06cab64038d70`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_primes_ap_cubes.py`](src/verify_primes_ap_cubes.py), [`lean/PrimesAPCubes.lean`](lean/PrimesAPCubes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adrian Dudek and Ethan Simpson Lee ([arXiv:2612.01218](https://arxiv.org/abs/2612.01218), *Explicit estimates for primes in arithmetic progressions in short intervals under GRH*) use trapezoidal smoothing and GRH explicit formulae to establish primes in specified residue classes between consecutive cubes `n^3` and `(n+1)^3`.

## Our Verified Contribution

1. **Consecutive-Cube Gap Mod-6 Identity, Trapezoidal Smoothing Kernel Symmetry & Reduced-Residue Necessity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) for all `n >= 1`, `(n+1)^3 - n^3 = 3n^2 + 3n + 1`, `3n^2 < (n+1)^3 - n^3 < 3(n+1)^2`, and `((n+1)^3 - n^3) % 6 = 1`; (b) exact trapezoidal smoothing kernel indicator sandwiching `b - a < (b - a) + h < (b + h) - (a - h)` and pointwise reflection symmetry `w(a + b - x) = w(x)` for ALL `x : Int`; and (c) any prime `p > q` with `p = k q + a` forces `gcd(a, q) = 1`.
2. **316-Check Cubes, Mod-4/6 Primes & Trapezoidal Kernel Audit (Python `0/0/0`):** Audits 200 consecutive-cube gap/mod-6 checks, 26 explicit prime-between-cubes intervals covering all reduced residue classes mod 4 & 6 (`n = 5..30`), and 90 exact rational trapezoidal kernel symmetry checks.
