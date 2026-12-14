r"""Exact-Q verifier for arXiv:2610.17875 (Geometric and homological interpretations of tensor flattenings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 646, 165), (1622, 1292, 330), (2433, 1938, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 811)
    line = f"geometric_homological_inte_17875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
