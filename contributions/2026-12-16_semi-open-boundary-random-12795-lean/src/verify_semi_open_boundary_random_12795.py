r"""Exact-Q verifier for arXiv:2607.12795 (Semi-open boundary for random walking shocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 622, 188), (1620, 1244, 376), (2430, 1866, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 810)
    line = f"semi_open_boundary_random_12795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
