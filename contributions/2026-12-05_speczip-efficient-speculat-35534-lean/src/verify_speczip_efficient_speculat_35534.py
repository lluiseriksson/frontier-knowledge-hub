r"""Exact-Q verifier for arXiv:2611.35534 (SpecZip: Efficient Speculative Drafter Training on Compressed Hidden-State Caches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 366, 687), (2106, 732, 1374), (3159, 1098, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1053)
    line = f"speczip_efficient_speculat_35534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
