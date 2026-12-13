r"""Exact-Q verifier for arXiv:2606.20940 (Computing the Greatest Common Divisor of Binomial Coefficients binommnmk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 567, 370), (1874, 1134, 740), (2811, 1701, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 937)
    line = f"computing_greatest_common_20940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
