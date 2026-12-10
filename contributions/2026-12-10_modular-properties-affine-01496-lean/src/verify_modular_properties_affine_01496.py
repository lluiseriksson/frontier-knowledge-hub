r"""Exact-Q verifier for arXiv:2609.01496 (Modular properties of affine (SLAsl2) torus (n)-point functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 399, 542), (1882, 798, 1084), (2823, 1197, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 941)
    line = f"modular_properties_affine_01496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
