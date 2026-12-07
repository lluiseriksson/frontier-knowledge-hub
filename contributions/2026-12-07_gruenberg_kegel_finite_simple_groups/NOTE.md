# Cycle #1395 — On Characterization of Finite Simple Groups by Order and Gruenberg–Kegel Graph

- **Source:** [arXiv:2612.06488](https://arxiv.org/abs/2612.06488) (`math.GR`)
- **Author:** K. A. Kovalchuk (Ilenko)
- **Scope:** Exact integer and prime-factorization verification of the paper's key number-theoretic and Gruenberg–Kegel prime-graph lemmas: Zsigmondy primitive prime divisors $R_m(q)$ (`Zhigmondy`), divisibility $r \in R_m(q) \implies r \equiv 1 \pmod{m}$ (`DND`), Lemma `GL1` ($R_{mk}(q) \subseteq R_m(q^k)$), Gerono theorem witness checks (`Gerono`), exact polynomial identities and non-square traps of Lemma `Nonsquares` parts (a), (b), (c) across odd $q \in [3, 45]$, plus the Gruenberg–Kegel 3-component prime-graph match $\Gamma(PSL_2(13)) = \Gamma(G_2(3))$ ($\{2,3\}, \{7\}, \{13\}$) and component disjointness for $PSL_2(p)$ ($p \equiv 1 \pmod 4, p \ge 13$), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact integer/prime): [`verify_gruenberg_kegel_finite_simple_groups.py`](verify_gruenberg_kegel_finite_simple_groups.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`GruenbergKegelFiniteSimpleGroups.lean`](lean/GruenbergKegelFiniteSimpleGroups.lean)
