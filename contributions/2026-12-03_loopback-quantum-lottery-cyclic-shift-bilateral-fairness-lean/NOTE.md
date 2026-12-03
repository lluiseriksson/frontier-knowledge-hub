# Loop-Back Quantum Lottery with Private Selection: Constructive Lean 4 Arbitrary-n Cyclic-Shift Bilateral Fairness & Loss-Conditioned Acceptance Identity

- **Original Paper:** Luis Adrian Lizama-Perez, [arXiv:2612.02205](https://arxiv.org/abs/2612.02205)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6f97dd56047331a1`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_quantum_lottery_cyclic.py`](src/verify_quantum_lottery_cyclic.py), [`lean/QuantumLotteryCyclic.lean`](lean/QuantumLotteryCyclic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luis Adrián Lizama-Pérez ([arXiv:2612.02205](https://arxiv.org/abs/2612.02205), *A Loop-Back Quantum Lottery with Private Selection of Winning Outcomes*) designs a passive-optical quantum lottery combining a hidden participant choice and a station reading via cyclic shift modulo `n`, proving bilateral fairness guarantees under uniform reading or uniform hidden choice.

## Our Verified Contribution

1. **Universal Arbitrary-`n` Cyclic-Shift Sum Invariance, Bilateral Lottery Fairness & Loss-Conditioned Identity (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY modulus `n > 0`, EVERY shift `c < n`, EVERY station reading `r < n`, and EVERY winning predicate `W : Nat → Bool`: (a) exact modular rotation-sum invariance `∑_{x < n} f ((x + c) % n) = ∑_{x < n} f (x % n)`; (b) bilateral fairness: BOTH fixed-choice averaging over uniform readings AND adversarial-station averaging over uniform hidden choices preserve the exact win count `∑_{x < n} W(x % n)` identically; and (c) cleared-denominator loss-conditioned fairness under choice-independent transmittance `η = a / b`.
2. **1,996-Check Cyclic-Shift & Loss-Fairness Audit (Python `0/0/0`):** Audits 960 fixed-choice checks, 960 adversarial-station checks over `n ∈ {4, 6, 8, 10, 12}`, and 76 optical-loss conditional fairness checks.
