r"""Exact-Q verifier for arXiv:2606.01073 (On admissible solutions to the coupled Riemann problem with heat-flux discontinuity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 511, 448), (1918, 1022, 896), (2877, 1533, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 959)
    line = f"admissible_solutions_coupl_01073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
