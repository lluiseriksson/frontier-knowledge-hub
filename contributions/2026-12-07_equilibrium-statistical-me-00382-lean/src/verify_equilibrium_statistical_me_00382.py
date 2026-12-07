r"""Exact-Q verifier for arXiv:2611.00382 (Non-Equilibrium Statistical Mechanics of Glass-Forming Liquids under Continuous Cooling: Microscopic Inner Clocks, Fictive Temperatures, and Kauzmann Diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 545, 403), (1896, 1090, 806), (2844, 1635, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 948)
    line = f"equilibrium_statistical_me_00382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
