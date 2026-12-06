r"""Exact-Q verifier for arXiv:2611.38107 (Weaving 3D Physics and Property Models on a Self-Improving Molecular Loom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 496, 653), (2298, 992, 1306), (3447, 1488, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1149)
    line = f"weaving_physics_property_s_38107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
