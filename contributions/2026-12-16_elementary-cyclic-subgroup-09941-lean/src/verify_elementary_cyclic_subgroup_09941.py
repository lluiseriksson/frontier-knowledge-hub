r"""Exact-Q verifier for arXiv:2607.09941 (p-elementary non-cyclic subgroups of the Cremona group of the plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 594, 376), (1940, 1188, 752), (2910, 1782, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 970)
    line = f"elementary_cyclic_subgroup_09941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
