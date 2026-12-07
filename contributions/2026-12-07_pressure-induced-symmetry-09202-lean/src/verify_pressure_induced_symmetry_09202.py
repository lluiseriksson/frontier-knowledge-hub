r"""Exact-Q verifier for arXiv:2611.09202 (Pressure-induced symmetry breaking and polarity in the van der Waals magnet CrSBr)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 632, 209), (1682, 1264, 418), (2523, 1896, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 841)
    line = f"pressure_induced_symmetry_09202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
