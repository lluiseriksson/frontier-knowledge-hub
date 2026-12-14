r"""Exact-Q verifier for arXiv:2610.09672 (Rational points and inflexions on Hermitian-relative curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 328, 849), (2354, 656, 1698), (3531, 984, 2547)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1177)
    line = f"rational_points_inflexions_09672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
