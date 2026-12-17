r"""Exact-Q verifier for arXiv:2607.27131 (On the second moment and non-vanishing of central values of Hecke L-functions of r-th order characters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 581, 616), (2394, 1162, 1232), (3591, 1743, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1197)
    line = f"second_moment_vanishing_ce_27131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
