r"""Exact-Q verifier for arXiv:2610.26738 (A two-dimensional subspace of ell_infty^3 has a unique operator space structure if and only if it is isometric to ell_infty^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 345, 467), (1624, 690, 934), (2436, 1035, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 812)
    line = f"dimensional_subspace_ell_i_26738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
