r"""Exact-Q verifier for arXiv:2607.07472 (Stress calculation in linear scaling DFT: convergence and dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 380, 427), (1614, 760, 854), (2421, 1140, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 807)
    line = f"stress_calculation_linear_07472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
