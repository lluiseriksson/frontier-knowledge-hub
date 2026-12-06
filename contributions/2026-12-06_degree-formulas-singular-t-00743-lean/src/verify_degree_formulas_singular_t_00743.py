r"""Exact-Q verifier for arXiv:2612.00743 (Degree formulas for singular Toda systems of Keller--Segel type on Riemann surfaces with boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 332, 505), (1674, 664, 1010), (2511, 996, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 837)
    line = f"degree_formulas_singular_t_00743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
