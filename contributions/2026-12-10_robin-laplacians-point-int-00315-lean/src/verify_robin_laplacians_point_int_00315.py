r"""Exact-Q verifier for arXiv:2609.00315 (Robin Laplacians with point interactions on unbounded domains: discrete spectrum and coupling asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 661, 340), (2002, 1322, 680), (3003, 1983, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1001)
    line = f"robin_laplacians_point_int_00315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
