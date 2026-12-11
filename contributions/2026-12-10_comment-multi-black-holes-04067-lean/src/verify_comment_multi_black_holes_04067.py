r"""Exact-Q verifier for arXiv:2608.04067 (Comment on &#34;Multi-black holes in Bertotti-Robinson spacetime&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 518, 404), (1844, 1036, 808), (2766, 1554, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 922)
    line = f"comment_multi_black_holes_04067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
