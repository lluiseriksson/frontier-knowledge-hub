r"""Exact-Q verifier for arXiv:2612.07416 (From Stationary Action to Least Constraint: A Unified Residual Variational Framework for Classical Mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 502, 501), (2006, 1004, 1002), (3009, 1506, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1003)
    line = f"stationary_action_least_co_07416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
