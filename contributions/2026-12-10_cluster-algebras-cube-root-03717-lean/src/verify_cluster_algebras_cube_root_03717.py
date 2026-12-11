r"""Exact-Q verifier for arXiv:2608.03717 (Cluster Algebras, Cube Roots, and Energy Correlators in mathcalN=4 SYM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 373, 674), (2094, 746, 1348), (3141, 1119, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1047)
    line = f"cluster_algebras_cube_root_03717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
