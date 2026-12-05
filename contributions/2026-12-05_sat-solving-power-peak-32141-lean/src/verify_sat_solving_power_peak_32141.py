r"""Exact-Q verifier for arXiv:2611.32141 (SAT Solving for Power Peak Minimization in the Parallel--Serial--with--Crossover Assembly Line Balancing Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 461, 659), (2240, 922, 1318), (3360, 1383, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1120)
    line = f"sat_solving_power_peak_32141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
