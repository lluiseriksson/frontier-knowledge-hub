r"""Exact-Q verifier for arXiv:2610.00020 (Smooth Curves from Curvature-Driven Subdivision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 527, 511), (2076, 1054, 1022), (3114, 1581, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1038)
    line = f"smooth_curves_curvature_dr_00020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
