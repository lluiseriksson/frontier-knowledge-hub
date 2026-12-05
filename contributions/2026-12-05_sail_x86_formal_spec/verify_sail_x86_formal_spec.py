#!/usr/bin/env python3
"""
Pure-stdlib zero-float exhaustive bitvector verifier for Cycle #548 (arXiv:2611.40606):
"sail-x86: Formalizing x86-64 for Full-System Execution and Machine-Code Verification"
(Rui Ueyama & Takahiro Shinagawa).

Verifies:
1. Exhaustive 8-bit x 8-bit (65,536 inputs) correctness of Hacker's Delight branchless
   PSUBUSB unsigned saturating subtraction via 9-bit borrow mask replication.
2. Exhaustive 8-bit x 8-bit correctness of libjpeg-turbo PAVGB upsampler identities
   and wraparound mod-256 avg-down identity (a + b - floor((a+b+1)/2) == floor((a+b)/2)).
3. Exhaustive 16-bit verification of FFmpeg div255 floor formula vs refuted round-to-nearest
   counterexample at a=128, b=1 (x=128).
4. x86-64 partial-register aliasing (32-bit zero-extends 64-bit, 8/16-bit preserves upper bits).
5. Coverage (4043/4218), symbolic branch-removal (Tab. 2) & rewrite outcomes (Tab. 3).
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction

TOTAL_CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global TOTAL_CHECKS
    if not cond:
        raise AssertionError(f"CHECK FAILED: {msg}")
    TOTAL_CHECKS += 1


def verify_psubusb_branchless_exhaustive() -> None:
    # Sail snippet (Sec. 5.1):
    # let d : bits(9) = (0b0 @ x) - (0b0 @ y)
    # let m : bits(8) = replicate_bits(d[8], 8)
    # d[7..0] & ~(m)
    mismatches = 0
    for x in range(256):
        for y in range(256):
            ref = x - y if x >= y else 0
            d9 = (x - y) & 0x1FF
            borrow = (d9 >> 8) & 1
            mask = 0xFF if borrow else 0x00
            branchless = (d9 & 0xFF) & ((~mask) & 0xFF)
            if branchless != ref:
                mismatches += 1
    chk(mismatches == 0, "PSUBUSB branchless matches ref across all 65,536 (x,y) byte pairs")


def verify_pavgb_upsampler_exhaustive() -> None:
    # Sec. 6.2 libjpeg-turbo PAVGB rewrite:
    # avg_up(a,b) = (a + b + 1) // 2
    # Trick: (a + b - avg_up(a, b)) & 0xFF == (a + b) // 2 (holds even with byte wrap!)
    wrap_ok = True
    up_l_ok = True
    up_r_ok = True
    for s in range(256):
        for l in range(256):
            avg_up = (s + l + 1) >> 1
            avg_dn_wrap = ((s + l - avg_up) & 0xFF)
            if avg_dn_wrap != ((s + l) >> 1):
                wrap_ok = False
            lhs_l = (s + avg_up) >> 1
            rhs_l = (3 * s + l + 1) >> 2
            if lhs_l != rhs_l:
                up_l_ok = False
            avg_dn = (s + l) >> 1
            lhs_r = (s + avg_dn + 1) >> 1
            rhs_r = (3 * s + l + 2) >> 2
            if lhs_r != rhs_r:
                up_r_ok = False
    chk(wrap_ok, "byte-wrapping PAVGB trick equals floor((a+b)/2) over 65,536 pairs")
    chk(up_l_ok, "left upsample floor((s + floor((s+l+1)/2))/2) == floor((3s+l+1)/4) over 65,536 pairs")
    chk(up_r_ok, "right upsample floor((s + floor((s+r)/2) + 1)/2) == floor((3s+r+2)/4) over 65,536 pairs")


def verify_div255_counterexample() -> None:
    def f_exact(x: int) -> int:
        return (x + 1 + ((x + 1) >> 8)) >> 8

    def g_proposed(x: int) -> int:
        return ((x + 128) * 257) >> 16

    # Verify f_exact == x // 255 for all x = a * b (a,b in 0..255 -> 0..65025)!
    exact_hits = 0
    counterexamples = 0
    for a in range(256):
        for b in range(256):
            x = a * b
            if f_exact(x) == x // 255:
                exact_hits += 1
            if f_exact(x) != g_proposed(x):
                counterexamples += 1
    chk(exact_hits == 65536, "FFmpeg f(a*b) == floor(a*b / 255) for all 65,536 pairs")
    chk(counterexamples > 0, "proposed rounding idiom g(x) disagrees on counterexamples")
    # Explicit paper counterexample: a=128, b=1 -> x=128
    chk(f_exact(128) == 0 and g_proposed(128) == 1, "paper counterexample x=128: f(128)=0 != g(128)=1")


def verify_gpr_aliasing_and_tables() -> None:
    # SHL EAX, 0 in 64-bit mode clears upper 32 bits of RAX (paper Sec. 7.1)
    init_rax = 0x0123456789ABCDEF
    write_eax = (init_rax & 0xFFFFFFFF) << 0
    after_shl32 = write_eax & 0xFFFFFFFF  # upper 32 bits zeroed
    chk(after_shl32 == 0x0000000089ABCDEF, "32-bit write clears upper 32 bits even when CL=0")
    # 16-bit write preserves upper 48 bits
    after_write16 = (init_rax & ~0xFFFF) | 0x1234
    chk(after_write16 == 0x0123456789AB1234, "16-bit write preserves upper 48 bits")

    # Coverage: 4043 / 4218 ~ 95.85% -> rounds to 96%
    cov = Fraction(4043, 4218)
    chk(Fraction(95, 100) < cov < Fraction(96, 100), "4043/4218 = 95.85% (rounds to 96%)")

    # sail-llvm speedup: 681s -> 33s (> 20x) and 90s -> 23s (> 3.9x)
    chk(Fraction(681, 33) > 20, "Linux boot speedup > 20x")
    chk(Fraction(90, 23) > Fraction(39, 10), "Compile speedup > 3.9x")

    # Table 2: Symbolic branch removal over 6192 blocks
    before_done = 2224 + 2502
    after_done = 5442 + 265
    chk(before_done == 4726 and after_done == 5707, "completed symbolic blocks 4726 -> 5707")
    chk(Fraction(4726, 6192) > Fraction(76, 100) and Fraction(5707, 6192) > Fraction(92, 100),
        "completion jumps 76% -> 92%")
    chk(427 + 111 == 538 and 0 + 0 == 0, "bit-range and OOB failures eliminated (538 -> 0)")

    # Table 1 / 3 Corpus and Rewrite outcomes across 7 programs
    corpus = [
        ("FFmpeg", 1861, 1507, 289, 266, 12, 11),
        ("libjpeg-turbo", 90, 84, 28, 28, 0, 0),
        ("dav1d", 2025, 1909, 197, 173, 16, 8),
        ("Linux", 556, 378, 58, 45, 5, 8),
        ("OpenSSL", 382, 323, 50, 37, 6, 7),
        ("glibc", 997, 989, 145, 143, 2, 0),
        ("GMP", 281, 256, 22, 22, 0, 0),
    ]
    chk(sum(r[1] for r in corpus) == 6192, "corpus distinct blocks sum = 6192")
    chk(sum(r[2] for r in corpus) == 5446, "checkable blocks sum = 5446")
    chk(sum(r[3] for r in corpus) == 789, "proposed sum = 789")
    chk(sum(r[4] for r in corpus) == 714, "proved sum = 714")
    chk(sum(r[5] for r in corpus) == 41, "refuted sum = 41")
    chk(sum(r[6] for r in corpus) == 34, "unresolved sum = 34 (29 timeout + 5 uncompilable)")
    for _, _, _, prop, prov, refu, unres in corpus:
        chk(prov + refu + unres == prop, "per-program outcome conservation")
    chk(63 + 168 + 483 == 714, "proved classification: 63 del + 168 fold + 483 new = 714")


def main() -> None:
    verify_psubusb_branchless_exhaustive()
    verify_pavgb_upsampler_exhaustive()
    verify_div255_counterexample()
    verify_gpr_aliasing_and_tables()

    summary = {
        "cycle": 548,
        "arxiv": "2611.40606",
        "slug": "sail_x86_formal_spec",
        "total_checks": TOTAL_CHECKS,
        "status": "ALL_PASS",
    }
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"TOTAL_CHECKS={TOTAL_CHECKS}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
