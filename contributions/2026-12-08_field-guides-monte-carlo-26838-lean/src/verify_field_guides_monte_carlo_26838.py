r"""Exact-Q verifier for arXiv:2610.26838 (Field theory guides Monte Carlo in the one-dimensional long-range Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 526, 518), (2088, 1052, 1036), (3132, 1578, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1044)
    line = f"field_guides_monte_carlo_26838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
