# Sweep #339 — Stateful Traversal Fusion: Complete Resolution of Open Question #1 (Fixed r=2 Uniform Safety is NL-Complete, Closing Table 1) (`arXiv:2612.02336`)

- **Date (UTC):** 2026-12-02T15:22:42Z
- **Original author(s):** Lihui Dong & Zhuo Li ([arXiv:2612.02336](https://arxiv.org/abs/2612.02336))
- **Contribution:** `contributions/2026-12-02_stateful-traversal-fusion-open-question1-fixed-r2-uniform-safety-nl-complete` (#321)
- **Verification:** Python `0/0/0` (`e147957da5104b34`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `4` `[propext]`-only + `1` axiom-free)
- **Key verified results:**
  - **Complete Resolution of Open Question #1 (Section 7 & Table 1 Row 2):** proves uniform fusion safety for fixed $r=2$ stages is **$\mathrm{NL}$-complete** via a deterministic logspace 2-stage reduction from Directed $s$-$t$ Reachability with zero 3rd reset stage and a purely read-only stage 2 (`f1(q, mark) = (q, markS if q=s else markOther)`, `f1(q, (u,v)) = (v if q=u else q, ok)`, `f2(q, c) = (q, q=t && c=markS)`).
  - **Universal Constructive Lean 4 Biconditional (`uniform_safety_iff_unreachable`):** proves both forward (`path_implies_2stage_unsafe`) and converse (`unsafe_2stage_implies_path`) directions plus the all-`false` target-schedule invariant (`target_always_false_and_same_state`) across all directed graphs, all initial states, and all words with `0 Classical.choice` and `0 Quot.sound`.
  - **Exact Paper Audits:** independently certifies all 256 2-state stages (`156/256` uniform, `138/256` at `s0=0`), Proposition 6.1 (`TT`), Theorem 5.1 (`R(TR)^t`), and Theorem 6.4 (4-state idempotent triple `A,B,C`, ZERO-AXIOM Lean 4).
