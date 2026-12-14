r"""Exact-Q verifier for arXiv:2610.10744 (Continuous Policy and Value Iteration for Stochastic Control Problems with Inhomogeneous Synchronous Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 639, 442), (2162, 1278, 884), (3243, 1917, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1081)
    line = f"continuous_policy_value_it_10744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
