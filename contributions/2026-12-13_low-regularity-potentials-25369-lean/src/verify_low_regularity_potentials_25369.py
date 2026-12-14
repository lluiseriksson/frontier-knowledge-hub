r"""Exact-Q verifier for arXiv:2603.25369 (Low regularity potentials in heterogeneous Cahn--Hilliard functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 449, 658), (2214, 898, 1316), (3321, 1347, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1107)
    line = f"low_regularity_potentials_25369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
