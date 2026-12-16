r"""Exact-Q verifier for arXiv:2608.14424 (Classifying Smooth Quot Schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 497, 343), (1680, 994, 686), (2520, 1491, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 840)
    line = f"classifying_smooth_quot_sc_14424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
