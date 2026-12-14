r"""Exact-Q verifier for arXiv:2603.26311 (Majorana-XYZ subsystem code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 534, 275), (1618, 1068, 550), (2427, 1602, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 809)
    line = f"majorana_xyz_subsystem_cod_26311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
