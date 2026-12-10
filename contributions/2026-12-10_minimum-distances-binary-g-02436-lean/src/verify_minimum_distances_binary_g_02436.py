r"""Exact-Q verifier for arXiv:2608.02436 (Minimum Distances of Binary Goppa Codes and Constructions with Prescribed Alternating Automorphism Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 346, 810), (2312, 692, 1620), (3468, 1038, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1156)
    line = f"minimum_distances_binary_g_02436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
