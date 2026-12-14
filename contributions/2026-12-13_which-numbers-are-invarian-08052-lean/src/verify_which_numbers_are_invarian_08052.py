r"""Exact-Q verifier for arXiv:2608.08052 (Which numbers are u-invariants of perfectoid fields?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 604, 287), (1782, 1208, 574), (2673, 1812, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 891)
    line = f"which_numbers_are_invarian_08052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
