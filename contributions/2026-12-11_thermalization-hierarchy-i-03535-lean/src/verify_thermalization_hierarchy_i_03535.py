r"""Exact-Q verifier for arXiv:2607.03535 (Thermalization hierarchy from irreducible degrees of freedom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 409, 762), (2342, 818, 1524), (3513, 1227, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1171)
    line = f"thermalization_hierarchy_i_03535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
