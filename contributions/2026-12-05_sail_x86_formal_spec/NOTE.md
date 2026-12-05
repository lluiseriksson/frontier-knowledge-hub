# Cycle #548 — sail-x86: Formalizing x86-64 for Full-System Execution and Machine-Code Verification

- **arXiv:** [`2611.40606`](https://arxiv.org/abs/2611.40606) ([cs.PL] / [cs.OS] / [cs.LO])
- **Authors:** Rui Ueyama, Takahiro Shinagawa (The University of Tokyo)
- **Domain:** Formal ISA Specification / Sail / Symbolic Equivalence Checking
- **Slug:** `sail_x86_formal_spec`

## Paper Summary & Audit Notes

Ueyama & Shinagawa formalize **sail-x86**, an executable Sail specification of **x86-64** (~`28,000` LOC across `50` files) covering **`4,043 / 4,218` (`95.9%`)** instructions from Intel's Software Developer's Manual (SDM) plus real/protected/long mode, 5-level paging, interrupts/exceptions, SMM, and VMX:

1. **Layered Hardware + OS Validation & Manual Bug Discovery (`Sec. 4`, `Tab. 1`, `Sec. 7`):**
   - `139,622` hardware differential tests on AMD Ryzen Threadripper 7980X and `142,006` on Intel Xeon Platinum 8562Y+, plus unmodified OS boots (`Linux 6.19.6`, `kvm-intel` nested guest, `FreeBSD 14.5`, `Windows 3.1`/`95`, `FreeDOS 1.3`, `MS-DOS 6.22`, `Haiku R1b5`, `xv6`, `memtest86+ 7.20`).
   - Built ahead-of-time `sail-llvm` (`i128` temporaries + polymorphic bitvector specialization), cutting compile time `90s -> 23s` (`3.9x`) and Linux boot `681s -> 33s` (`20.6x`).
   - Exposed an **Intel SDM bug** in `SHL EAX, CL` (`CL = 0` must still zero upper 32 bits of `RAX`, corrected June 2026), an **AMD/Intel vs SDM divergence** where Linux `bitops` relies on `BSF`/`BSR` preserving destination on `0`, and `3` + `72` omitted x87 encodings.
2. **Branchless Refactoring for Symbolic Execution (`Sec. 5`, `Tab. 2`):**
   - Proved `509` SMT equivalences across `138` branchless bit-manipulation rewrites (e.g., `PSUBUSB` via $9$-bit borrow replication: $\max(x - y, 0) = ((x - y) \bmod 256) \ \& \ \neg m$).
   - Across `6,192` straight-line blocks (`377,716` ASM LOC from `FFmpeg`, `libjpeg-turbo`, `dav1d`, `Linux`, `OpenSSL`, `glibc`, `GMP`), `60s` symbolic completion jumped `4,726 -> 5,707` (`76% -> 92%`), single-path blocks jumped `2,224 -> 5,442`, and both bit-range (`427 -> 0`) and OOB-vector (`111 -> 0`) linearization failures disappeared; also fixed an upstream Isla simplifier bug (`isla#106`).
3. **Assembly Rewrite Verification (`Sec. 6`, `Tab. 3`):**
   - On `5,446` single-path blocks, LLM rewrites proposed `789` shorter sequences (`6,192` total, removing `1,436 / 12,186` instructions across proved blocks): `714` proved equivalent (`63` dead-code deletes + `168` instruction foldings + `483` new instructions), `41` refuted (`39` dropped `RSP` updates; plus FFmpeg `div255` counterexample `f(128)=0 != 1=g(128)`), `34` unresolved (`29` timeouts + `5` uncompilable).
   - Highlighted `libjpeg-turbo` `PAVGB` SSE2 rewrite (`27 -> 13` instructions) via exact byte arithmetic identity $\lfloor (s + \lfloor (s + l + 1)/2 \rfloor)/2 \rfloor = \lfloor (3s + l + 1)/4 \rfloor$.

## Verification Artifacts

- [`SailX86FormalSpec.lean`](SailX86FormalSpec.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited cleanly: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_sail_x86_formal_spec.py`](verify_sail_x86_formal_spec.py): Pure-stdlib exhaustive bitvector verifier (`python3 -W error`, zero floats) testing `2^16 = 65,536` `PSUBUSB` borrow-mask inputs, `65,536` `PAVGB` upsampler identities (`a, b in 0..255`), `65,536` `div255` pairs exposing `x=128`, `64`-bit partial-register `SHL` clearing, and Tables `2–3` exact accounting.
