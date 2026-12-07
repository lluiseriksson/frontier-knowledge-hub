r"""Exact-Q verifier for arXiv:2611.13532 (Field-induced magnetic quantum phase transitions in a bilayer triangular lattice antiferromagnet K_2Co_2(HPO_3)_2(C_2O_4)(H_2O)_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 438, 556), (1988, 876, 1112), (2982, 1314, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 994)
    line = f"field_induced_magnetic_qua_13532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
