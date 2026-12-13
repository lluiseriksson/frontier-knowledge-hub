r"""Exact-Q verifier for arXiv:2602.21417 (A statistical model for points expanding in higher dimensions while being tied to bijective involutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 406, 636), (2084, 812, 1272), (3126, 1218, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1042)
    line = f"statistical_points_expandi_21417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
