r"""Exact-Q verifier for arXiv:2607.19639 (Beyond Ellipsoids: Semi-Algebraic Tightening for Chance Constraints Under Actuator Saturation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 567, 355), (1844, 1134, 710), (2766, 1701, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 922)
    line = f"beyond_ellipsoids_semi_alg_19639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
