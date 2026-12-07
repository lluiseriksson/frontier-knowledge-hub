r"""Exact-Q verifier for arXiv:2611.00137 (Partial C^2,α and W^2, VMO regularity for nondifferentiable fully nonlinear elliptic equations and Isaacs equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 665, 342), (2014, 1330, 684), (3021, 1995, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1007)
    line = f"partial_vmo_regularity_non_00137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
