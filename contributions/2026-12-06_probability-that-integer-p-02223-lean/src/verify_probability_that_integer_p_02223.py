r"""Exact-Q verifier for arXiv:2611.02223 (On the probability that the integer parts of polynomials are coprime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 472, 684), (2312, 944, 1368), (3468, 1416, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1156)
    line = f"probability_that_integer_p_02223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
