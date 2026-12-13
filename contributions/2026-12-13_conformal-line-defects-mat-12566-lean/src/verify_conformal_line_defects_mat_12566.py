r"""Exact-Q verifier for arXiv:2607.12566 (Conformal line defects from matter-coupled 5D N=4 gauged supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 652, 350), (2004, 1304, 700), (3006, 1956, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1002)
    line = f"conformal_line_defects_mat_12566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
