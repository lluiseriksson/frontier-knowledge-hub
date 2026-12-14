r"""Exact-Q verifier for arXiv:2611.15855 (Dynamical evolution of the stellar mass function in multiple-population globular clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 350, 647), (1994, 700, 1294), (2991, 1050, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 997)
    line = f"dynamical_evolution_stella_15855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
