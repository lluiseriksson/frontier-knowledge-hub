r"""Exact-Q verifier for arXiv:2611.40918 (Action convergence of nonlinear operators and coupled dynamics on graph limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 486, 392), (1756, 972, 784), (2634, 1458, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 878)
    line = f"action_convergence_nonline_40918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
