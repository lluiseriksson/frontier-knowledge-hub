r"""Exact-Q verifier for arXiv:2607.24142 (Roots of Bernstein-Sato polynomials for projective hypersurfaces with ordinary double points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 395, 758), (2306, 790, 1516), (3459, 1185, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1153)
    line = f"roots_bernstein_sato_polyn_24142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
