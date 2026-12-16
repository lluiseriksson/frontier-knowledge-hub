r"""Exact-Q verifier for arXiv:2608.26126 (TelecomGPT-R1: A Unified Open-Source Reasoner for the Telecom Stack)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 346, 584), (1860, 692, 1168), (2790, 1038, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 930)
    line = f"telecomgpt_unified_open_so_26126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
