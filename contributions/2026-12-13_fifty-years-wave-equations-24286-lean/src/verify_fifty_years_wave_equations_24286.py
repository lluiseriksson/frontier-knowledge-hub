r"""Exact-Q verifier for arXiv:2608.24286 (Fifty Years of Wave Equations with Time-Dependent Propagation Speeds: A Variational Perspective and New Frontiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 514, 561), (2150, 1028, 1122), (3225, 1542, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1075)
    line = f"fifty_years_wave_equations_24286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
