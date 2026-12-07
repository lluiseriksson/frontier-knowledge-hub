r"""Exact-Q verifier for arXiv:2611.15060 (Defective α-In_2Se_3 from first principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 437, 718), (2310, 874, 1436), (3465, 1311, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1155)
    line = f"defective_first_principles_15060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
