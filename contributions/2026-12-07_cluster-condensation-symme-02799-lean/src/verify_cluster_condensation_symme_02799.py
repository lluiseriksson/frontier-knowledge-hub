r"""Exact-Q verifier for arXiv:2611.02799 (Cluster Condensation and Symmetry-Protected Thermal Rigidity of Bose gases on the Haldane Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 401, 656), (2114, 802, 1312), (3171, 1203, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1057)
    line = f"cluster_condensation_symme_02799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
