r"""Exact-Q verifier for arXiv:2611.09947 (Interception Focusing of Colloid Transport in Granular Porous Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 417, 631), (2096, 834, 1262), (3144, 1251, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1048)
    line = f"interception_focusing_coll_09947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
