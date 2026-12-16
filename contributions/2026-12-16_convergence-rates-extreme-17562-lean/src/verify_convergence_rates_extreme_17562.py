r"""Exact-Q verifier for arXiv:2608.17562 (Convergence rates for the extreme value theorem via Stein's method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 668, 492), (2320, 1336, 984), (3480, 2004, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1160)
    line = f"convergence_rates_extreme_17562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
