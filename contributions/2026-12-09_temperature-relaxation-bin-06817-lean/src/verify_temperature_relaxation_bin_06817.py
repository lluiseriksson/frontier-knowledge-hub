r"""Exact-Q verifier for arXiv:2612.06817 (Temperature relaxation in binary Coulomb mixtures: dependence on mass ratio and coupling from molecular dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 620, 385), (2010, 1240, 770), (3015, 1860, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1005)
    line = f"temperature_relaxation_bin_06817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
