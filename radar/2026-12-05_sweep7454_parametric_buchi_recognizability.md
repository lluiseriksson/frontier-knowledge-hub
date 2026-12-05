# Sweep #7454 — Parametric Recognizability over the Integers (`arXiv:2611.41371`, Cycle #542)

- **Date:** 2026-12-05
- **Paper:** *Parametric Recognizability over the Integers*, `arXiv:2611.41371` (`Automata Theory / Parametric Buchi Arithmetic`)
- **Contribution:** [#7192 — `contributions/2026-12-05_parametric_buchi_recognizability/NOTE.md`](../contributions/2026-12-05_parametric_buchi_recognizability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7479` | **Lemma ID:** `LEM-2026-12-05-333315902`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float cert PASS (`TOTAL_CHECKS=382`) + Lean 4.36.0 (`20` thms, `0 sorry`, `0` bad axioms) (SHA-256 `1f3fe585062aee34ae9dcc1caae51958ffa16c64ce1b749a7819e12d25ecf10b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
20 zero-axiom constructive Lean 4.36.0 theorems formalizing signed k-msdf padding/inverse identities, base-t ones-mask recursion, P_t bitwise power tests, Example B mod-3 periodicity, Algo 3 forward/backward quotient steps, Lemma 11 squared hyperbola bounds, S_t gap, and carry-free [1..t-2] digits
Verified 382 pure-stdlib exact checks covering finite-automaton step equivalence, quotient hyperbola closure across bases k in 2..6, exact 1223211123 base-10 counter decomposition (u_id, u_inc, u_dec disjointness), and modular root t=16 (8256 = 86*96)
Confirmed base-dependent validity (Example 2 valid exclusively at k=3) and P_t(x) characterization across bases t in 2..6
