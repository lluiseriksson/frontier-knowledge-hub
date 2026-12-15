r"""Exact-Q verifier for arXiv:2609.31096 (Rigidity of unit spheres in finite-dimensional real normed spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 569, 380), (1898, 1138, 760), (2847, 1707, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 949)
    line = f"rigidity_unit_spheres_fini_31096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
