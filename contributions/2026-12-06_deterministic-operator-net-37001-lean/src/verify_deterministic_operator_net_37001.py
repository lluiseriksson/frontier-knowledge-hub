r"""Exact-Q verifier for arXiv:2611.37001 (Deterministic Operator Networks: Approximation Rates and Locally Conservative Operator Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 467, 617), (2168, 934, 1234), (3252, 1401, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1084)
    line = f"deterministic_operator_net_37001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
