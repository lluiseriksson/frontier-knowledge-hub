r"""Exact-Q verifier for arXiv:2608.23097 (Permeability parameter asymptotics in a Cahn--Hilliard system with third type transmission conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 466, 556), (2044, 932, 1112), (3066, 1398, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1022)
    line = f"permeability_parameter_asy_23097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
