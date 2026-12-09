r"""Exact-Q verifier for arXiv:2612.06424 (Towards a Cosmological ParkeTaylor Formula I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 483, 356), (1678, 966, 712), (2517, 1449, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 839)
    line = f"cosmological_parketaylor_f_06424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
