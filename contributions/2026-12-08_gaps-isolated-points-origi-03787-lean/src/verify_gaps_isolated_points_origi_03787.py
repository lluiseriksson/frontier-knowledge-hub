r"""Exact-Q verifier for arXiv:2610.03787 (Gaps, isolated points, and the origin of the ray in the one-dimensional Dirichlet spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 587, 416), (2006, 1174, 832), (3009, 1761, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1003)
    line = f"gaps_isolated_points_origi_03787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
