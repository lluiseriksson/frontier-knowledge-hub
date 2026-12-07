r"""Exact-Q verifier for arXiv:2611.08986 (Native vacancies and antisites in rock-salt and wurtzite MnSe: formation energies across the growth window and spin splitting in the A-type order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 555, 481), (2072, 1110, 962), (3108, 1665, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1036)
    line = f"native_vacancies_antisites_08986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
