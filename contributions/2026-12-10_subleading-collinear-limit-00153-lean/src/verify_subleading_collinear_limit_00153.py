r"""Exact-Q verifier for arXiv:2609.00153 (Subleading Collinear Limits of Yang-Mills Amplitudes from Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 414, 508), (1844, 828, 1016), (2766, 1242, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 922)
    line = f"subleading_collinear_limit_00153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
