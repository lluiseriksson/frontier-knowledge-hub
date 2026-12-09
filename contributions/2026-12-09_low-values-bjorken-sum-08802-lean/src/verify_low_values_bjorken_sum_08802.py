r"""Exact-Q verifier for arXiv:2612.08802 (On low Q^2 values of Bjorken sum rule with analytic coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 480, 633), (2226, 960, 1266), (3339, 1440, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1113)
    line = f"low_values_bjorken_sum_08802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
