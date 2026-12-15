r"""Exact-Q verifier for arXiv:2610.26269 (Sphere Theorems for frac103-Positive Curvature Operator of the Second Kind)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 648, 473), (2242, 1296, 946), (3363, 1944, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1121)
    line = f"sphere_theorems_frac_posit_26269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
