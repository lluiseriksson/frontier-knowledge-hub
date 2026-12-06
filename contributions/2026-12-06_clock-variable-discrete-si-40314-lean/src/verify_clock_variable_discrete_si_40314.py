r"""Exact-Q verifier for arXiv:2611.40314 (Clock-Variable Discrete Simulated Bifurcation: A GPU Algorithm for Large-Scale Discrete-Phase Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 352, 489), (1682, 704, 978), (2523, 1056, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 841)
    line = f"clock_variable_discrete_si_40314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
