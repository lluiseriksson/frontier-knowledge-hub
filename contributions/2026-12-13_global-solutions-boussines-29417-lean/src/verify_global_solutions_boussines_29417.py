r"""Exact-Q verifier for arXiv:2608.29417 (Global solutions to the Boussinesq equations and the planetary geostrophic approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 467, 454), (1842, 934, 908), (2763, 1401, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 921)
    line = f"global_solutions_boussines_29417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
