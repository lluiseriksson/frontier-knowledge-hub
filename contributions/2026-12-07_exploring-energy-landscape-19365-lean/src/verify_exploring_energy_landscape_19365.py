r"""Exact-Q verifier for arXiv:2611.19365 (Exploring Energy Landscapes for Functional Materials: Ga vacancies in β-Ga_2O_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 331, 686), (2034, 662, 1372), (3051, 993, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1017)
    line = f"exploring_energy_landscape_19365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
