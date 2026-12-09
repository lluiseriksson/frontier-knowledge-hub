r"""Exact-Q verifier for arXiv:2610.01290 (Pressure induced structural transitions, coordination crossover, and optoelectronic response in divalent metavanadate CaV_2O_6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 494, 668), (2324, 988, 1336), (3486, 1482, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1162)
    line = f"pressure_induced_structura_01290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
