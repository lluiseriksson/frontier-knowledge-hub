# 2612.11356 — Deterministic Enumeration of Primes in Linear Bit Time on Multitape Turing Machines

- **Paper:** *Deterministic Enumeration of Primes in Linear Bit Time on Multitape Turing Machines*, `arXiv:2612.11356`
- **Core Results Formalized & Verified:**
  1. **Harvey's $\mathbb{F}_2[[x]]$ Quadratic-Form Identity (`thm:harvey`)**: Exact verification of $H_1(x) + H_2(x) + H_3(x) = \sum_{m \ge 1\text{ odd}} \sum_{p \ge 3\text{ prime}} \sum_{\nu \ge 1} x^{m^2 p^\nu}$ in $\mathbb{F}_2[[x]]$ up to $X = 600$, confirming cancellation of all $\nu \ge 2$ prime-power triples to recover the unique odd square-prime indicator $A(r)$.
  2. **Exact Digit-Sum Carry Detection (`lem:carry`)**: Formalization and verification of $E - \sum_{j \ge 0} d_j = (2^b - 1)\sum_{j \ge 1}\gamma_j \ge 0$, guaranteeing zero-false-negative carry-overflow certification from a single unweighted companion run.
  3. **Moduli & Bluestein Chirp Bounds (`lem:moduli`, `eq:rho-def`, `eq:Nhat`)**: Exact verification of odd squarefree quadratic-residue density $\rho(U)/U = 2^{-\omega(U)}\prod_{p\mid U}(1+1/p)$, alternating rational $\log 2$ series enclosure $[q^-, q^+]$, BCH syndrome distinctness modulo $W_1$, and Bluestein product identity $i j = \binom{i+j}{2} - \binom{i}{2} - \binom{j}{2}$.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_linear_time_mtm_primes.py` -> exact integer, $\mathbb{F}_2[[x]]$, carry-detection, $\rho(U)$, and `Fraction` $\log 2$ checks (`OVERALL: ALL PASS`).
  - `lean lean/LinearTimeMtmPrimes.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
