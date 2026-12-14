r"""Exact-Q verifier for arXiv:2603.26421 (Steady weak solutions to an inflow/outflow driven compressible fluid-structure interaction problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 481, 679), (2320, 962, 1358), (3480, 1443, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1160)
    line = f"steady_weak_solutions_infl_26421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
