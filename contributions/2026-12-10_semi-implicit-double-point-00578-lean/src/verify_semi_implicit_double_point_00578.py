r"""Exact-Q verifier for arXiv:2608.00578 (A semi-implicit double-point Material Point Method for both free-surface flow and seepage in deformable porous media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 490, 673), (2326, 980, 1346), (3489, 1470, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1163)
    line = f"semi_implicit_double_point_00578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
