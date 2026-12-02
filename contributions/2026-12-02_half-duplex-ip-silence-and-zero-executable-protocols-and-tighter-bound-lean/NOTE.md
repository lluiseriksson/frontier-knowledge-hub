# Improved Bounds on Half-Duplex Communication Complexity (`arXiv:2612.00305`): Executable Lean 4 Verification of BOTH Inner-Product Protocols (`thm:ub-ip-in-s` & `th:ip0`) & Exact Pigeonhole Round Bound

- **Original Paper:** Yuriy Dementiev, Artur Ignatiev, Anna Kogan, Ivan Mihajlin, Timofey Moskalenko, Varvara Prozorova, Anastasiia Salimova, Lev Shpraidun, Alexander V. Smal & Tatiana Valinurova, *"Improved Bounds on Half-Duplex Communication Complexity"*, [arXiv:2612.00305](https://arxiv.org/abs/2612.00305) (2026).
- **Attribution & Scope:** Both half-duplex Inner Product protocols — the silence-model protocol achieving $\mathrm{C}_s(\mathrm{IP}_n) \le \lceil n/2 \rceil + 2$ (`thm:ub-ip-in-s`, originally announced by Valinurova) and the zero-model protocol achieving the first nontrivial sub-linear bound $\mathrm{C}_0(\mathrm{IP}_n) \le \lceil 7n/8 \rceil + 4$ (`th:ip0`) — are due to Dementiev et al. (`arXiv:2612.00305`). Our contribution is a complete executable, zero-`Classical.choice` Lean 4.36.0 verification of BOTH protocols for ALL input lengths $n \in \mathbb{N}$ (proving exact channel semantics, Stage-1 silence agreement, arbitrary-length correctness, and the tighter exact pigeonhole bound $\lfloor 7\lceil n/2 \rceil / 4 \rfloor + 4 \le \lceil 7n/8 \rceil + 4$ which saves `1` round on every even $n$ not divisible by `8`), paired with an exhaustive zero-float Python simulation over all `81,920` input pairs (`n = 7` and `n = 8`, `0` errors).

## Verified Results

1. **Silence-Model Inner Product Protocol (`thm:ub-ip-in-s` — `ip_silence_block_invariant`, `ip_silence_protocol_correct_all_lengths`):**
   Formalizes the exact half-duplex silence channel (`send0/send1/recv`) and proves (`[propext]` only, `0 Classical.choice`) that for ALL 16 block pairs and ALL list lengths $B = \lceil n/2 \rceil$, `silAliceAcc ps ^^ silBobAcc ps = ipList ps` in `B + 2 = ⌈n/2⌉ + 2` rounds.
2. **Zero-Model Inner Product Protocol (`th:ip0` — `ip_zero_psi_and_two_stage_block_invariant`, `ip_zero_protocol_correct_and_exact_round_bound`):**
   - Formalizes the exact zero-model channel (where silence and receiving `0` are indistinguishable), the 4-entry decomposition $\mathrm{IP}_2(a, b) = \psi(a, b) \oplus [a = 11] \oplus [b = 11]$, and all 4 columns of Table `tab:other-cases`.
   - Proves across all `64` `(mode, a, b)` triples that Alice and Bob agree identically on Stage-1 silence, that Alice's trigger block NEVER enters Stage 2, and that `zeroFlipA ^^ zeroFlipB = ip2`.
   - Proves for EVERY list length $B = \lceil n/2 \rceil$ exact protocol correctness AND the exact pigeonhole round bound:
     $$R \le 2 + B + (B - \lceil B/4 \rceil) + 2 = \lfloor 7 B / 4 \rfloor + 4 \le \lceil 7 n / 8 \rceil + 4,$$
     with strict 1-round savings $\lfloor 7 B / 4 \rfloor + 4 = \lceil 7 n / 8 \rceil + 3$ for EVERY even $n$ with $8 \nmid n$.
3. **Exhaustive Executable Simulation (`verify_half_duplex_ip.py`):**
   Simulates BOTH protocols end-to-end on ALL `65,536` pairs for `n = 8` and ALL `16,384` pairs for `n = 7` (`81,920` pairs total, `0` errors) and verifies the exact round-bound saving across `n = 1..200` (`75/200` strict 1-round improvements).

## Reproducibility

- **Python (`0/0/0` AST audit, `SHA256-16: 89bc8de129fa7c10`):**
  ```bash
  python -W error src/verify_half_duplex_ip.py
  ```
- **Lean 4.36.0 (`4/4` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/HalfDuplexIP.lean
  ```
