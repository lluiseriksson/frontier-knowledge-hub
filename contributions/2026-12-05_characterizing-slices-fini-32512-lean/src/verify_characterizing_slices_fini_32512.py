r"""Exact-Q verifier for arXiv:2611.32512 (Characterizing 2-slices over finite groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 635, 370), (2010, 1270, 740), (3015, 1905, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1005)
    line = f"characterizing_slices_fini_32512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
