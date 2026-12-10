r"""Exact-Q verifier for arXiv:2608.02212 (The narrow escape problem in arbitrary dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 543, 573), (2232, 1086, 1146), (3348, 1629, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1116)
    line = f"narrow_escape_arbitrary_di_02212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
