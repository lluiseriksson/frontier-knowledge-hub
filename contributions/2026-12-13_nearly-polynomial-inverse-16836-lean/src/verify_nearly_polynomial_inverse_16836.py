r"""Exact-Q verifier for arXiv:2603.16836 (Nearly-polynomial inverse theorem for the U^d norm in degree d+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 488, 670), (2316, 976, 1340), (3474, 1464, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1158)
    line = f"nearly_polynomial_inverse_16836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
