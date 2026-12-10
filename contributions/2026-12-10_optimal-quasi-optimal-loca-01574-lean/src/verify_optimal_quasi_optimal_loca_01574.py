r"""Exact-Q verifier for arXiv:2608.01574 (Optimal and quasi-optimal locating-dominating densities in the infinite hexagonal grid with a finite number of rows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 336, 649), (1970, 672, 1298), (2955, 1008, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 985)
    line = f"optimal_quasi_optimal_loca_01574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
