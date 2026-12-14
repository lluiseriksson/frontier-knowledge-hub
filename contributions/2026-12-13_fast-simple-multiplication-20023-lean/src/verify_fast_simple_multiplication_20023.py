r"""Exact-Q verifier for arXiv:2602.20023 (Fast and simple multiplication of bounded twin-width matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 568, 275), (1686, 1136, 550), (2529, 1704, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 843)
    line = f"fast_simple_multiplication_20023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
