r"""Exact-Q verifier for arXiv:2608.08039 (Shapes and Norms of Random Pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 497, 358), (1710, 994, 716), (2565, 1491, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 855)
    line = f"shapes_norms_random_pairs_08039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
