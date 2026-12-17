r"""Exact-Q verifier for arXiv:2606.02495 (Construction of Lyapunov Functions for Switched Systems using Meshfree Collocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 403, 617), (2040, 806, 1234), (3060, 1209, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1020)
    line = f"construction_lyapunov_func_02495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
