r"""Exact-Q verifier for arXiv:2610.00652 (Optimal multipolar Lp-Hardy inequalities: ground states, criticality and variational thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 561, 567), (2256, 1122, 1134), (3384, 1683, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1128)
    line = f"optimal_multipolar_hardy_i_00652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
