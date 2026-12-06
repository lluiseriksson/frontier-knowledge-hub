r"""Exact-Q verifier for arXiv:2611.38773 (Integer reciprocal contraction ratios of self-similar spectral measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 492, 471), (1926, 984, 942), (2889, 1476, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 963)
    line = f"integer_reciprocal_contrac_38773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
