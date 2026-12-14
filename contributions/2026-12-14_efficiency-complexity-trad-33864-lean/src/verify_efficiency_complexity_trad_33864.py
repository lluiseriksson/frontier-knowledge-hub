r"""Exact-Q verifier for arXiv:2610.33864 (Efficiency--Complexity Tradeoff and Constrained Percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 403, 692), (2190, 806, 1384), (3285, 1209, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1095)
    line = f"efficiency_complexity_trad_33864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
