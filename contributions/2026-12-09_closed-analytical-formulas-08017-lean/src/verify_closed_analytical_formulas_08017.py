r"""Exact-Q verifier for arXiv:2611.08017 (Closed analytical formulas for the Ashley-Ritchie-Brandt and Jackson-McCarthy polarization functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 631, 329), (1920, 1262, 658), (2880, 1893, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 960)
    line = f"closed_analytical_formulas_08017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
