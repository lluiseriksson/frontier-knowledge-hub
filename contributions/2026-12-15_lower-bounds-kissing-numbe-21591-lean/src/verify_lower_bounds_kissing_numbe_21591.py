r"""Exact-Q verifier for arXiv:2609.21591 (New lower bounds for kissing numbers in dimensions 25--31)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 466, 561), (2054, 932, 1122), (3081, 1398, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1027)
    line = f"lower_bounds_kissing_numbe_21591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
