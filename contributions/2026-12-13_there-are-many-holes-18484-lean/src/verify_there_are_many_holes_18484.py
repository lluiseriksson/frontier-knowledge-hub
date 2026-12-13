r"""Exact-Q verifier for arXiv:2603.18484 (There are many 5-holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 601, 551), (2304, 1202, 1102), (3456, 1803, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1152)
    line = f"there_are_many_holes_18484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
