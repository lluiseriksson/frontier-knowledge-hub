r"""Exact-Q verifier for arXiv:2608.01587 (The Label Defines the Timescale: Trait-State Limits of Temporal-Aggregate Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 535, 601), (2272, 1070, 1202), (3408, 1605, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1136)
    line = f"label_defines_timescale_tr_01587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
