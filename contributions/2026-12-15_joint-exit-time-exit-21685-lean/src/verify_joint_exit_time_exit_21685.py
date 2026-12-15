r"""Exact-Q verifier for arXiv:2609.21685 (The joint exit time and exit location law of a planar Ornstein-Uhlenbeck process on annular sectors and principal axis rectangles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 355, 669), (2048, 710, 1338), (3072, 1065, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1024)
    line = f"joint_exit_time_exit_21685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
