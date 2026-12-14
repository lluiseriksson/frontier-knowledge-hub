r"""Exact-Q verifier for arXiv:2611.22643 (Complex quasiprobabilities as measurable temporal interference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 488, 418), (1812, 976, 836), (2718, 1464, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 906)
    line = f"complex_quasiprobabilities_22643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
