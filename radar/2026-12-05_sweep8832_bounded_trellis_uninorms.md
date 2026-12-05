# Sweep #8832 — Closure & Interior Uninorm Constructions on Bounded Trellises (`arXiv:2611.26204`, Cycle #604)

- **Date:** 2026-12-05
- **Paper:** *Uninorm constructions on bounded trellises via closure and interior operators*, `arXiv:2611.26204` (`Fuzzy Logic, Non-Transitive Bounded Trellises & Uninorm Algebra`)
- **Contribution:** [#8525 — `contributions/2026-12-05_bounded_trellis_uninorms/NOTE.md`](../contributions/2026-12-05_bounded_trellis_uninorms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8862` | **Lemma ID:** `LEM-2026-12-05-333315963`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 410 exact checks PASS on proper non-transitive trellis Z (125 associativity triples, 25 commutativity pairs, 625 joint-increasingness checks); Lean 4.36.0 `BoundedTrellisUninorms.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `e05fcd92768c2b83db4b7424e6a3022917b1409ef6baa62a0056624de6e25878`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Exact Closure/Interior Uninorm Characterization (`Theorem thm:U1`):** Under ambient right-transitivity `(C1)`, $U_1(x,y)$ via $c_e(x)=\mathrm{cl}(x)\wedge(x\vee e)$ and $m_e(x,y)=(x\wedge y)\wedge e$ on $I_e$ forms a uninorm iff `(C2)` and joint-increasing idempotence `(C4)` hold, with dual interior conditions `(I1)–(I4)`.
**Strict Partition Separation & Proper Non-Transitive Witness (`lem:images`, `Example ex:C1-not-necessary`):** Explicit 5-element pseudo-ordered trellis $Z=\{0,a,b,e,1\}$ ($a\preceq b\preceq e,\ a\not\preceq e$) violates `(C1)` yet still yields an associative, commutative, jointly increasing uninorm.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 410 zero-float Python checks covering all $5^3=125$ associativity triples, commutativity, four-variable joint increasingness, and multiset decomposition.
