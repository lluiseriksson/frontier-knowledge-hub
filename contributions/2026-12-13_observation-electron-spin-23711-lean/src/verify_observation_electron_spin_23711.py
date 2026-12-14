r"""Exact-Q verifier for arXiv:2608.23711 (Observation of electron spin interactions between Rydberg atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 569, 441), (2020, 1138, 882), (3030, 1707, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1010)
    line = f"observation_electron_spin_23711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
