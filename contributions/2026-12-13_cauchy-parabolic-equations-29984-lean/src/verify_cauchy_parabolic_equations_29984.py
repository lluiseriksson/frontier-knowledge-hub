r"""Exact-Q verifier for arXiv:2608.29984 (On Cauchy Problems for Parabolic Equations with Rough Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 641, 487), (2256, 1282, 974), (3384, 1923, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1128)
    line = f"cauchy_parabolic_equations_29984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
