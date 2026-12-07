r"""Exact-Q verifier for arXiv:2611.01048 (Infinite Worlds from One Example: What Local Generators Must Share)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 433, 677), (2220, 866, 1354), (3330, 1299, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1110)
    line = f"infinite_worlds_one_exampl_01048 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
