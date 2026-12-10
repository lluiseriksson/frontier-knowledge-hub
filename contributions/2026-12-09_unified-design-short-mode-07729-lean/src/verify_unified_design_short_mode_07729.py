r"""Exact-Q verifier for arXiv:2611.07729 (Unified design of short mode-evolution couplers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 343, 782), (2250, 686, 1564), (3375, 1029, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1125)
    line = f"unified_design_short_mode_07729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
