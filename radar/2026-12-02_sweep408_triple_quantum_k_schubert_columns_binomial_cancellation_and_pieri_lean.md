# Sweep #408 — Triple Quantum K-Theoretic Schubert Calculus: Constructive Lean 4 Proof of Column-to-Block Binomial Cancellation (lem:columns) & Exact Z[beta,t,x] Grothendieck Pieri (`arXiv:2612.01878`)

- **Date (UTC):** 2026-12-02T19:50:51Z
- **Original author(s):** Matthew J. Samuel ([arXiv:2612.01878](https://arxiv.org/abs/2612.01878))
- **Contribution:** `contributions/2026-12-02_triple-quantum-k-schubert-columns-binomial-cancellation-and-pieri-lean` (#391)
- **Verification:** Python `0/0/0` (`b9b6282ef79b64ad`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`):** proves the full `Int` binomial theorem from first principles and derives the core cancellation identity `sum_{r=0}^n C(n,r)(bt)^r(1-bt)^{n-r} = 1` of Lemma `lem:columns` (`eq:block-columns`), plus the exact `S_3` `K`-Pieri identity `G_{132} x_1 = G_{312} + G_{231} + beta G_{321}` and `k = 2` top-block identity.
  - **Exact Pure-`Z` Multivariate Symbolic Audit:** certifies `eq:block-columns` identically in `Z[beta,t,x_1..x_k]` for `k = 1..6` (`126` monomials) and constructs all `6` `S_3` `beta`-Grothendieck polynomials via isobaric divided differences `pi_i`, verifying braid & `K`-Pieri identities.
