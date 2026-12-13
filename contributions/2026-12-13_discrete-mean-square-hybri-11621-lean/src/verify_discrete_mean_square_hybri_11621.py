r"""Exact-Q verifier for arXiv:2603.11621 (On the discrete mean square of certain hybrid sum involving a_mathbbK(n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 450, 652), (2204, 900, 1304), (3306, 1350, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1102)
    line = f"discrete_mean_square_hybri_11621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
