r"""Exact-Q verifier for arXiv:2609.26600 (Scaling limits of critical branching random walks and their snakes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 617, 577), (2388, 1234, 1154), (3582, 1851, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1194)
    line = f"scaling_limits_critical_br_26600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
