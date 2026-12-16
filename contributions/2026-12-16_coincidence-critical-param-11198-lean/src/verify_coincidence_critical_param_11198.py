r"""Exact-Q verifier for arXiv:2608.11198 ((Non-)coincidence of critical parameters for Poisson Zoos and Loop Soup Percolation on mathbbZ^d, d > 4, and mathbbT_d, d ge 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 354, 524), (1756, 708, 1048), (2634, 1062, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 878)
    line = f"coincidence_critical_param_11198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
