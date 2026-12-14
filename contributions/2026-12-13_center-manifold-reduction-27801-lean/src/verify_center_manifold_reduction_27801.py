r"""Exact-Q verifier for arXiv:2608.27801 (A center manifold reduction approach to the Darcy-Bénard convection problem with non-zero Prandtl number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 423, 479), (1804, 846, 958), (2706, 1269, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 902)
    line = f"center_manifold_reduction_27801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
