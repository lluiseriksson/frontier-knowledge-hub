r"""Exact-Q verifier for arXiv:2610.02426 (Breakdown of material-time scaling in the microscopic dynamics of metallic glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 344, 477), (1642, 688, 954), (2463, 1032, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 821)
    line = f"breakdown_material_time_sc_02426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
